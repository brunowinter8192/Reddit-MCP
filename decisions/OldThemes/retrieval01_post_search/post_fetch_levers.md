# Post-Fetch Levers vs RAG Indexing Cost (assessment 2026-06-12)

Forward-looking investigation framing — deferred to a fresh session. Consolidates what is already known (OldThemes empirical findings + `reddit-cli-reference` endpoint docs) about how much MORE / better-aggregated Reddit data the tools could fetch, weighed against the RAG indexing-cost bottleneck that drove the current low fetch caps.

## Current production state (IST, user-confirmed 2026-06-12)

`index_subreddits` per query:
- Post fetch: `/r/{sub}/search`, **5 posts/sub** (`limit=5`), single sort mode (`sort=relevance`), `t=all`, `restrict_sr=true`, `type=link`, `raw_json=1`.
- Comments: per post `/r/{sub}/comments/{id}`, `sort=top limit=1000` -> ~all t1 in one call -> top-10 by score kept.

The 5-posts/sub cap is a deliberate **indexing-cost workaround, NOT an API limit** (user-confirmed). RAG indexing is the bottleneck: ~1.08s/chunk -> ~43 min/query at limit=100 (~2400 chunks); ~9 min even at limit=20. Source: `decisions/OldThemes/retrieval01_post_search/2026-05-26_meta_tool_indexing_findings.md` Finding 3.

## Levers identified (unused headroom)

| Lever | Headroom | Evidence |
|---|---|---|
| More posts/sub | `/r/{sub}/search` allows **100**/call (we use 5) | reference: `www_reddit_com_dev_api.md` (limit default 25, max 100) |
| Multi-sort fan-out | 5 modes `relevance/hot/top/new/comments` nearly disjoint, ~407 unique/query | `dev/api_limits` Finding 2; 8/10 mode-pairs zero overlap |
| Listing endpoints | `/r/{sub}/{hot,new,top,rising,controversial}` as extra fan-out sources | meta_tool pivot; note `rising` hard-capped at 25 |
| Pagination | `after`/`before` cursors used NOWHERE; we are hard-capped at the first <=100 call | reference docs (all listings paginate) |
| Two-endpoint discovery | `/subreddits/search` + `/api/subreddit_autocomplete_v2` (limit max 10), dedup, native order | `decisions/OldThemes/discovery01_search_subreddits/two_endpoint_target_design.md` (documented, NOT migrated) |

## Core tension

Every lever increases post volume -> more chunks -> multiplies the indexing bottleneck. The investigation is NOT "fetch more" in isolation; it is "which lever delivers the best on-topic-data-per-indexing-second", given:
- Global `search_posts` is too noisy (~25% on-topic) -> subreddit-restricted is the right frame.
- `restrict_sr=true` (which we set) produced 0 results in one probe case (`subreddit_discovery_2026-05-27.md` Probe 6) -> revisit.
- Persistent curated-subreddit collection + daily-cron was floated as an alternative to per-query indexing (sub-second UX, no per-query freshness).

## Open question for the fresh session

Given the indexing bottleneck, what is the right fetch shape? Candidates: raise limit/sub modestly (5->N), add 1-2 disjoint sort modes, or restructure to a persistent curated-subreddit collection + incremental update. Needs an indexing-cost-vs-coverage eval, not a fetch-volume eval alone.

## Sources

- `decisions/discovery01_search_subreddits.md`, `decisions/retrieval01_post_search.md`
- `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md`
- `decisions/OldThemes/retrieval01_post_search/2026-05-26_pivot_to_meta_tool.md`, `.../2026-05-26_meta_tool_indexing_findings.md`
- `dev/api_limits/`, `dev/subreddit_discovery/`, `dev/meta_tool_probe/`
- `reddit-cli-reference`: `www_reddit_com_dev_api.md` (endpoint args + per-call limits)
