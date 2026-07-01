# Post Search

## Status Quo (IST)

Two CLI paths share the same pipeline (`index_subreddits_workflow` in `src/reddit/index_subreddits.py`); they differ only in subreddit count and per-sub fetch limit:

| Path | CLI subcommand | Subreddits | Per-sub limit |
|---|---|---|---|
| Standard | `index_subreddits` | 1+ (caller-supplied list) | 5 (default) |
| Deep-dive | `deep` | exactly 1 | 50 |

`index_subreddits_workflow(query, subreddits, skip_index=False, limit=5)` accepts a caller-controlled `limit` parameter (default 5). It passes `limit` to `fetch_all_subs()` (in `fetch_posts.py`), which passes it to `fetch_sub_posts()`. `fetch_sub_posts()` uses `limit` as the `limit` param in the OAuth search request. The `LIMIT = 5` module-level constant in `fetch_posts.py` remains the default at every level; `index_subreddits` dispatch passes no `limit` arg and therefore uses 5. `deep` dispatch passes `limit=50`.

Pipeline (both paths): **empty-query guard** (returns error before token acquisition if `query.split()[:3]` is empty) → **cached OAuth token** via `get_read_headers()` (disk cache `~/.reddit-cli/token_cache.json`, JWT `exp` check, 300s margin; Chrome mint only on miss/expiry — see `decisions/auth03_oauth_token.md`) → per-sub fan-out with **keyword fallback** (`fetch_all_subs()` calls `keyword_fallback()` from `client.py` independently per subreddit: cap at 3 keywords, drop-from-back 3→2→1, triggers only on 0 results; `oauth.reddit.com/r/{sub}/search`, `sort=relevance, t=all, limit=<N>, restrict_sr=true, type=link, raw_json=1`, Bearer headers, 1s sleep between calls) → cross-batch dedup (post_id from `{sub}__{post_id}.md` filename stem + title-hash from `# title` line) → intra-batch F4A (title-hash, keep highest-score) → comments fetch per net-new post (see `retrieval02_comment_tree.md`) → write net-new MDs (selftext passed through `strip_reddit_chrome_links()` from `src/reddit/text_cleaning.py` at render time in `build_markdown()`) → optional RAG index (skipped when `--skip-index`). Public `www.reddit.com` endpoint is IP-blocked; all reads are now via `oauth.reddit.com` with Bearer token.

Per-sub log: `keyword_level=N, posts_found=M, unique_so_far=K`. Per-post logs in `fetch_post_comments_md()` (in `fetch_posts.py`) and `write_new_posts()` (in `index_subreddits.py`) — see `decisions/retrieval02_comment_tree.md` IST.

## Evidenz

**Probe 8 — Layer-4 validation (`dev/subreddit_discovery/08_layer4_top5_per_sub.py`, report `dev/subreddit_discovery/08_layer4_top5_per_sub_reports/`):**
- 10 L4 test queries × 4 discovered subs × top-5 by Reddit relevance = 40 API calls, 10 MD reports
- 9/10 gold posts HIT, 8 of them at rank 1 in the primary sub
- Conclusion: Reddit's per-sub relevance order is strong enough for well-formulated L4 queries — no post-hoc reranking by score/engagement needed

**Probe 9 — structural garbage filter negative result (`dev/subreddit_discovery/09_garbage_filter_probe.py`, report `dev/subreddit_discovery/09_garbage_filter_probe_reports/`):**
- 8 structural filters (no-body, upvote_ratio, score+comments thresholds, title patterns for drama/announcements, title-hash dedup) against 200 hand-classified posts
- Useful recall: 68% (39/57 USEFUL survive); garbage recall: 48% (48/100 caught)
- Algorithmic content filtering kills more USEFUL than it catches GARBAGE — dead end for production
- Title-hash dedup (F4A) works as intended for obvious crossposts, highest-score instance is kept

**Manual eyeball classification (`dev/subreddit_discovery/eyeball_classification_report.md`):** 57 USEFUL / 43 PARTIAL / 100 GARBAGE across 200 posts. Garbage pattern split: ~40% topic-dependent (semantic), ~40% structurally detectable, ~5% crosspost duplicates.

**Probe 5 (`dev/subreddit_discovery/05_probe_content_search.py`):** Dedup ratio per post_id = 1.00 across 4 subs × 7 queries. Indicates post_id dedup finds no duplicates — but probe 9 F4A shows title-hash dedup does find crossposts (same title, different post_ids across subs).

**02-probe — end-to-end indexing duration (`dev/meta_tool_probe/02_index_5_per_sub.py`, report `dev/meta_tool_probe/02_index_5_per_sub_reports/2026-05-28_claude_code_workflow_tips.md`, dataset: `reddit_posts`, tuple 1: `claude code workflow tips` × 4 claude subs, 17 posts / 69 chunks):**

| Stage | Duration |
|---|---|
| Stage 1 fetch (4 API calls + 1s sleep each) | 6.38s |
| Stage 2 write Markdown (17 files) | ~0s |
| Stage 3 index (chunk + embed 69 chunks) | 76.59s |
| Stage 4 search (`rag-cli search_hybrid`) | 3.89s |

- Fetch: 20 posts (5 per sub, all unique IDs) → 17 after F4A title-hash dedup (3 crossposts dropped)
- Indexing bottleneck: 76.6s for 17 posts / 69 chunks (~1.11s/chunk embedding latency on Qwen3-8B)
- Extrapolation limit=5 production: 4 subs → 15–20 posts → ~70–80 chunks → ~75–90s indexing
- Gold post `1oivjvm` (tuple 1, r/ClaudeAI): fetched, 27 chunks indexed, appears in RAG search at rank 2/3/7 of 12; score range 0.9981–0.9999
- F4A dedup: 3 crossposts detected, higher-score instance kept — mechanism works as specified

## Offene Fragen

- **Content-hash vs title-hash for dedup:** title-hash catches obvious crossposts. Same-content / different-title (reposts with edits) stays open. Observe in production whether frequency justifies a content-hash layer.
- **L4 query wording robustness:** probe 8 T9 shows that when L4 matches neither title nor body, Reddit does not find the post. Production question: LLM-preprocess L4 into 2-3 wording variants and union the pools? Probe still pending.
- **Comments integration (planned):** comments are not co-indexed in the `index_subreddits` pipeline. Design is settled (top 10 by score, depth-agnostic, tree-grouped MDs, metadata reduction to title only), production migration pending — see `decisions/OldThemes/retrieval02_comment_tree/2026-05-28_probe_and_md_design.md` and `decisions/retrieval02_comment_tree.md` for probe data and architecture. Pre-migration step: wipe the current test collection, then clean re-index with comments-enabled MDs.

## Quellen

- `dev/meta_tool_probe/02_index_5_per_sub.py` + report `dev/meta_tool_probe/02_index_5_per_sub_reports/2026-05-28_claude_code_workflow_tips.md` — end-to-end indexing duration baseline
- `dev/subreddit_discovery/08_layer4_top5_per_sub.py` + reports — Layer-4 validation
- `dev/subreddit_discovery/09_garbage_filter_probe.py` + reports — negative-result structural filtering
- `dev/subreddit_discovery/eyeball_test_suite.md` — 10 four-layer tuples with gold posts
- `dev/subreddit_discovery/eyeball_classification_report.md` — manual classification of 200 posts
- `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md` — full process trail (probes 1–9, four-layer methodology, production-direction decision)
