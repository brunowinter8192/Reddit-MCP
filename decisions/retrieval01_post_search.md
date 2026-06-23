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

**Probe 8 — Layer-4 Validation (`dev/subreddit_discovery/08_layer4_top5_per_sub.py`, Report `dev/subreddit_discovery/08_layer4_top5_per_sub_reports/`):**
- 10 L4-Test-Queries × 4 discovered Subs × top-5 by Reddit-relevance = 40 API-Calls, 10 MD-Reports
- 9/10 Gold-Posts HIT, 8 davon auf Rank 1 im primären Sub
- Conclusion: Reddit's Per-Sub-Relevance-Order ist für gut formulierte L4-Queries stark genug — kein post-hoc Reranking nach Score/Engagement nötig

**Probe 9 — Structural Garbage Filter Negative-Result (`dev/subreddit_discovery/09_garbage_filter_probe.py`, Report `dev/subreddit_discovery/09_garbage_filter_probe_reports/`):**
- 8 strukturelle Filter (no-body, upvote_ratio, score+comments-thresholds, title-patterns für Drama/Announcements, title-hash dedup) gegen 200 hand-klassifizierte Posts
- Useful Recall: 68% (39/57 USEFUL überleben), Garbage Recall: 48% (48/100 erwischt)
- Algorithmische Content-Filterung killt mehr USEFUL als sie GARBAGE rettet — Sackgasse für Production
- Title-Hash-Dedup (F4A) funktioniert wie gewünscht für offensichtliche Crossposts, höchst-Score-Instance wird behalten

**Manuelle Eyeball-Klassifikation (`dev/subreddit_discovery/eyeball_classification_report.md`):** 57 USEFUL / 43 PARTIAL / 100 GARBAGE über 200 Posts. Garbage-Pattern-Aufteilung: ~40% topic-abhängig (semantisch), ~40% strukturell erkennbar, ~5% Crosspost-Duplikate.

**Probe 5 (`dev/subreddit_discovery/05_probe_content_search.py`):** Dedup-Ratio per post_id = 1.00 über 4 Subs × 7 Queries. Indiziert dass post_id-Dedup keine Duplikate findet — aber Probe 9 F4A zeigt: Title-Hash-Dedup findet sehr wohl Crossposts (gleicher Title, verschiedene post_ids zwischen Subs).

**02-Probe — End-to-End Indexing Duration (`dev/meta_tool_probe/02_index_5_per_sub.py`, Report `dev/meta_tool_probe/02_index_5_per_sub_reports/2026-05-28_claude_code_workflow_tips.md`, Dataset: `reddit_posts`, Tupel 1: `claude code workflow tips` × 4 claude-Subs, 17 Posts / 69 Chunks):**

| Stage | Duration |
|---|---|
| Stage 1 fetch (4 API calls + 1s sleep each) | 6.38s |
| Stage 2 write Markdown (17 files) | ~0s |
| Stage 3 index (chunk + embed 69 chunks) | 76.59s |
| Stage 4 search (`rag-cli search_hybrid`) | 3.89s |

- Fetch: 20 Posts (5 per Sub, alle unique IDs) → 17 nach F4A-Title-Hash-Dedup (3 Crossposts gedroppt)
- Indexing Bottleneck: 76.6s für 17 Posts / 69 Chunks (~1.11s/Chunk Embedding-Latenz auf Qwen3-8B)
- Extrapolation limit=5 Production: 4 Subs → 15–20 Posts → ~70–80 Chunks → ~75–90s Indexing
- Gold-Post `1oivjvm` (Tupel 1, r/ClaudeAI): gefetcht, 27 Chunks indexiert, erscheint in RAG-Search Rank 2/3/7 von 12; Score-Range 0.9981–0.9999
- F4A-Dedup: 3 Crossposts erkannt, higher-score-Instance behalten — Mechanismus funktioniert wie spezifiziert

## Recommendation (SOLL)

**Keep** — `index_subreddits` migrated to validated 5-per-sub + title-hash-dedup + persistent-collection pattern (see § Status Quo). 02-probe baseline measurement confirms expected indexing latency (~76s for 17 posts / 69 chunks at ~1.1s/chunk).

Open observability item: Content-Hash layer for same-content/different-title reposts is NOT implemented — observe in production whether frequency justifies adding a third dedup layer. Currently: post_id + title-hash only.

## Offene Fragen

- **Content-Hash vs Title-Hash für Dedup:** Title-Hash fängt offensichtliche Crossposts. Same-Content / Different-Title (Reposts mit Edits) bleibt offen. Empirisch in Production beobachten ob Häufigkeit Content-Hash-Layer rechtfertigt.
- L4-Query-Wording-Robustness: Probe 8 T9 zeigt, dass wenn L4 weder Title noch Body matched, Reddit den Post nicht findet. Production-Frage: L4 LLM-vorverarbeiten zu 2-3 Wording-Varianten und Union der Pools? Probe noch ausstehend.
- **Comments-Integration (in Planung):** Comments werden nicht im `index_subreddits` Pipeline mit-indexiert. Design steht (Top 10 by Score depth-agnostisch, tree-grouped MDs, Metadata-Reduktion auf Title only), Production-Migration pending — siehe `decisions/OldThemes/comments_integration/2026-05-28_probe_and_md_design.md` und `decisions/retrieval02_comment_tree.md` für Probe-Daten und Architektur. Pre-Migration-Step: aktuelle Test-Collection wipen, dann clean re-index mit Comments-enabled MDs.

## Quellen

- `dev/meta_tool_probe/02_index_5_per_sub.py` + Report `dev/meta_tool_probe/02_index_5_per_sub_reports/2026-05-28_claude_code_workflow_tips.md` — End-to-End Indexing Duration Baseline
- `dev/subreddit_discovery/08_layer4_top5_per_sub.py` + Reports — Layer-4-Validation
- `dev/subreddit_discovery/09_garbage_filter_probe.py` + Reports — Negative-Result Structural Filtering
- `dev/subreddit_discovery/eyeball_test_suite.md` — 10 4-Layer-Tupel mit Gold-Posts
- `dev/subreddit_discovery/eyeball_classification_report.md` — manuelle Klassifikation 200 Posts
- `decisions/OldThemes/subreddit_discovery_2026-05-27.md` — vollständiger Process-Trail (Probes 1–9, 4-Layer-Methodology, Production-Direction-Decision)
