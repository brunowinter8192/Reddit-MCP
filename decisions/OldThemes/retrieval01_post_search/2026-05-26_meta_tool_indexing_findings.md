# Meta-Tool Probe — Empirical Findings + Subreddit-Discovery Pivot (2026-05-26)

Follow-up iteration to `2026-05-26_pivot_to_meta_tool.md`. First concrete probe runs of the meta-tool concept in `dev/`. From the findings, a new architecture direction: subreddit discovery before search instead of global search.

## What This Phase Built

Three probe scripts in `dev/api_limits/`:

- `01_probe_payload.py` — per-tool max payload per call
- `02_probe_search_dedup.py` — search_posts with all 5 sort modes, dedup-yield analysis
- `03_inspect_full_post_body.py` — single-post inspection, verifies that the Reddit API delivers the full selftext

One probe script in `dev/meta_tool_probe/`:

- `01_index_and_search.py` — end-to-end: fetch → strip metadata → MD-per-post → workflow.py index-dir → rag-cli search_hybrid

## Finding 1 — Reddit API Delivers Full Bodies (No Extra Call Needed)

The `/search.json` response contains the full `selftext` per post plus ~108 top-level fields. `src/reddit/formatting.py` truncated client-side to 300 characters. For the tested post `1s2ci4f` ("Claude Code can now /dream") 1330 characters were delivered, of which 1030 (77%) are dropped by the formatter. This means: with 5 search_posts calls we get all body content of ~400 posts without a separate deep-dive.

Verified in `dev/api_limits/03_inspect_full_post_body.py`.

## Finding 2 — search_posts Multi-Mode Dedup Yield

5 sort modes (relevance / hot / top / new / comments) yield ~407 unique posts per query (yield 62-95% of the theoretical maximum of 500). 8 of 10 mode-pairs have zero overlap — the modes are nearly disjoint. `relevance` delivers the highest own-contribution (78% unique-to-this-mode), `top` the lowest (61%).

Consequence for fan-out: 5 search_posts calls give broader coverage than initially assumed. Aggregated numbers in `dev/api_limits/02_probe_search_dedup_reports/2026-05-26_search_dedup.md`.

## Finding 3 — Indexing Cost Is the Bottleneck (Per-Query Index Unusable)

Empirical run at LIMIT=5 (20 unique posts, 119 chunks):

| Stage | Duration |
|---|---|
| 1 — Fetch (5 API calls) | 10.7s |
| 2 — Write Markdown | <1s |
| 3 — **Indexing (workflow.py index-dir)** | **128.3s** |
| 4 — Search (search_hybrid) | 3.5s |
| **Total Wallclock** | **~142s** |

Per-chunk rate: **1.08 seconds/chunk**. Extrapolated to LIMIT=100 (~400 posts × 6 chunks/post = ~2400 chunks): **~43 minutes indexing per query**. Even at LIMIT=20 (~80 posts × 6 chunks ≈ 480 chunks) still ~9 minutes.

The bottleneck sits in the indexing stack (embedding-model inference, Postgres inserts) — not in Reddit's API. Fresh per-query collections are thus unusable for interactive user queries as conceived.

## Finding 4 — Global search_posts Is Semantically Too Noisy

At LIMIT=5 for query `"context window claude code"`, 20 posts land in the index, of which only **5 are on-topic content-wise** (two from r/ClaudeAI, one from r/codex, plus two marginally-relevant tool posts). The remaining 15 are off-topic keyword matches:

- r/apolloapp × 3 (blackout story 40KB plus two more)
- r/apple, r/eurovision, r/PokemonScarletViolet, r/politics (27KB protest post), r/LifeProTips (23KB), r/Music, r/news, r/WorldCup2026Tickets, r/NatureofPredators (sci-fi)
- An Uber-COO article discussing "AI budget costs" (marginally tangential)

Reddit's global search ranks heavily by all-time score and ignores thematic context — the largest off-topic posts (apolloapp 40KB, politics 27KB, LifeProTips 23KB) dominate pool volume. At LIMIT=100 the absolute on-topic share would be larger (more relevant posts included), but the signal-to-noise ratio remains unfavorable — Reddit's global search is conceptually not the tool for semantic topic matching.

Evidence in `dev/meta_tool_probe/01_index_and_search_reports/2026-05-26_context_window_claude_code.md` plus the list of indexed MDs under `RAG/data/documents/reddit_meta_probe/`.

## Architecture Implication — Subreddit Discovery Before Search

The natural constraint against the noise is **subreddit-restricted search**. Subreddits are designed exactly for this in Reddit's design.

Concretely as a sequence:

1. **Per user query, subreddit discovery first** — find the subreddits relevant to the topic. Methodically either via `search_subreddits` (currently not production-ready due to a null-subscribers crash and unreliable hit rate — see `dev/api_limits/01_probe_payload_reports/2026-05-26_max_payload.md`), via a curated domain → subreddit map, or via a third approach still to be conceived.
2. **Per matched subreddit, adapted query** — the search query is adapted to the context of the subreddit. In r/ClaudeCode there's no need to search for "claude" (obviously) — the query reduces to the specific aspect. In r/python the search query "context window" alone matches different posts than the same query in r/ClaudeAI.
3. **Within relevant subreddits, then the multi-mode fan-out** (`search_subreddit` × 5 modes or `get_*_posts` listings). Drastically fewer posts per query, drastically smaller indexing job.

Trade-off advantage of this approach:

- E.g. 3 relevant subreddits × 5 modes × 100 limit = 1500 posts pre-dedup → ~600-900 unique
- Of those expectably 80%+ on-topic (vs. ~25% for global search)
- Indexing reduces to the thematically focused subset

The critical engineering step for the next session is **subreddit discovery**. This is non-trivial because `search_subreddits` is currently unreliable.

## Probe Artifacts — Status Merged to `dev`

- `dev/api_limits/01_probe_payload.py` + report
- `dev/api_limits/02_probe_search_dedup.py` + report
- `dev/api_limits/03_inspect_full_post_body.py`
- `dev/api_limits/DOCS.md`
- `dev/meta_tool_probe/01_index_and_search.py` + report (LIMIT=5 run)
- `dev/meta_tool_probe/DOCS.md`

Observable artifact residue outside the repo:

- `RAG/data/documents/reddit_meta_probe/` contains the 20 MD files from the LIMIT=5 run plus residual JSON sidecars from the aborted LIMIT=100 run. Cleanup when no longer needed: `rm -rf <path>` plus `rag-cli delete --collection reddit_meta_probe`. Non-blocking.

## Open Questions for the Next Session

- **Subreddit-discovery mechanism**: `search_subreddits` is not directly usable due to null-subscribers crash + unreliable hit rate. Alternatives: (a) fix + retry, (b) curated domain → subreddit map as initial MVP, (c) LLM classification of a user query → subreddit suggestions.
- **Query adaptation per subreddit**: by what logic is the user query adapted per subreddit? Manually template-based (in r/ClaudeCode remove "claude"), LLM-based, or fixed-configured per subreddit?
- **Indexing-cost reduction**: parallel to subreddit discovery — hypotheses why 1s/chunk is so expensive (embedding-model size / Postgres inserts / sequential vs batch). If the stack achieves 200-500ms/chunk without a fundamental change, that opens medium LIMIT values (20-40) as practical.
- **Persistent-collection strategy as an alternative**: not indexing per-query but building a persistent RAG collection once for a curated subreddit list + daily-update cron. User queries then only go through RAG search (~3s latency instead of 2-40min). No per-query freshness but sub-second UX.

## Sources

- `decisions/OldThemes/retrieval01_post_search/2026-05-26_initial_scope.md` — first iteration
- `decisions/OldThemes/retrieval01_post_search/2026-05-26_pivot_to_meta_tool.md` — pivot to meta-tool
- `dev/api_limits/01_probe_payload_reports/2026-05-26_max_payload.md` — per-tool max-payload empirics
- `dev/api_limits/02_probe_search_dedup_reports/2026-05-26_search_dedup.md` — 5-mode yield
- `dev/meta_tool_probe/01_index_and_search_reports/2026-05-26_context_window_claude_code.md` — end-to-end run
