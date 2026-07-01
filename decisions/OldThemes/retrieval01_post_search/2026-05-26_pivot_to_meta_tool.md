# Reddit Eval — Pivot to Meta-Tool + RAG Eval (2026-05-26, same session)

Follow-up iteration to `2026-05-26_initial_scope.md`. The first file tried to construct a Reddit-native eval methodology (post_recall@K, target_recall@K, own schema). During the discussion it became clear that this is not the right approach. This file records the pivot.

## What Triggered the Pivot

Two insights from the first iteration:

1. **Reddit's information landscape is open and ambiguous.** RAG eval works because the universe is closed (250 chunks, every question stems from exactly one chunk, strict-construction relevance). Reddit's universe is open — the same question exists across many threads with different information content, no "correct" thread. Strict-construction becomes artificial.
2. **The tool pipeline is simultaneously eval subject and curation mechanism.** If the curator finds a thread with `search_subreddit` and the eval anchor is then also `search_subreddit`, we evaluate the tool against itself — circular. In RAG this problem is milder because the eval pipeline (search_hybrid) and the curator tools (manually reading the MDs) are different.

Plus pragmatically: Reddit threads are short, the signal is spread across many threads, a single tool call has high variance. A single tool test is not representative of what a user REALLY needs (they want information, not specific posts).

## New Direction — Reddit Is Data Acquisition, Eval Stays in RAG

User-facing should be ONE tool: `reddit-cli ask "<question>"`. Internally it does a fan-out over the existing Reddit toolset and dumps all results into a RAG collection. The actual answer then comes from a RAG search against this freshly built collection.

This means the Reddit-eval question is moot. We no longer measure "does `search_subreddit` find post X at rank K". We measure "does the top-K RAG answer contain the `identifying_quote`?" — and that is exactly the RAG eval methodology (see `decisions/eval01_methodology.md (RAG)`), not a new Reddit methodology.

## Architecture — Meta-Tool `reddit-cli ask`

Layers per request:

**1. Subreddit selection.** Three stages, in order: explicit via `--subreddits a,b,c` flag, else config default for a domain ("claude" → claudeai/claudecode/anthropic), else `search_subreddits <question> --limit 5` and take the top-3 by subscriber count + activity.

**2. Fan-out fetch.** Per selected subreddit, in parallel, the four listing tools: `get_top_posts`, `get_hot_posts`, `get_rising_posts`, `get_new_posts`, each limit 20. Plus optionally `search_subreddit` with the user query as an additional branch. Dedup by post_id during aggregation.

**3. Post filter.** From the ~80-100 posts (3 subreddits × 4 listings × 20, with dedup ~30-50), filter out the weak ones: score threshold (e.g. ≥3), minimum comment count (≥5), no pure image/video posts when the query is technical (URL filter on `i.redd.it`, `v.redd.it`, `imgur.com`). What remains: 15-25 serious candidates.

**4. Deep-dive on comments.** For the filtered posts, in parallel `get_post_comments` with `filter_spam=True`, `min_length=80`, depth cap at 3 (not 5 — DEPTH is currently hardcoded in `get_post_comments.py`, the meta-tool must work around this or the constant must become configurable).

**5. Aggregation.** Everything into one structured Markdown:
- Per post: header block (subreddit, score, post_id, author, created_utc, URL), then body, then a flat numbered comment list (with a "Replying to X" prefix for nested replies).
- File size estimated 50-200 KB plain text depending on subreddit activity.

**6. Index into an ephemeral RAG collection.** Write the MD into a `reddit_query_<hash>` collection (or a persistent `reddit_scratch` overwritten per query). RAG indexing produces dense + sparse embeddings.

**7. RAG search.** The original user query against the fresh collection, top-K with rerank (`search_hybrid` workflow from the RAG project). Output is the list of chunks with score and provenance (which Reddit post, which comment).

## API-Call Budget per Query

| Step | Calls | Time Share |
|---|---|---|
| `search_subreddits` (optional) | 1 | <1s |
| Fan-out 4 listings × N subreddits | 4N (e.g. N=3 → 12) | parallel, ~3-5s |
| `get_post_comments` × M filter survivors | M (e.g. 15-20) | parallel, ~5-8s |
| **Reddit-API total** | **~30-35 calls** | **~10-15s wallclock** |
| Markdown aggregation | 0 | <1s |
| RAG indexing (dense + sparse + storage) | — | ~10-25s depending on size |
| RAG search with rerank | — | ~2-3s |
| **End-to-End** | — | **~25-45s** |

At Reddit's ~60 calls/min budget with our clean user agent, a query batch fits comfortably. Parallel calls via Python `asyncio` (the pattern is already established in `cli.py` for write workflows). Sequential would mean ~30-40s for the Reddit calls alone — parallel brings that down to 10-15s, practically eliminating the Reddit-latency bottleneck.

## Latency Expectation (User-Facing)

**25-45 seconds end-to-end**. This is the critical characterization: the tool is NOT for interactive real-time questions, it is for research queries where the user is willing to wait 30-60 seconds for a consolidated answer. Compared to manual Reddit research (user browses 5+ threads themselves): 15+ minutes is realistic there. So 30-60s is massive time savings, just not sub-second.

Implementation implication: the tool gives progress output during the latency ("Subreddits selected: …", "Fetching 12 listings…", "Deep-diving 18 posts…", "Indexing 142 KB…", "Searching…"), so the user sees that something is happening and doesn't think the process is hanging.

## What Changes (or Doesn't) About the Reddit Toolset

The existing 14 CLI workflows remain as internal building blocks. They are the substrate of the meta-tool. User-facing, the project gets ONE primary tool (`reddit-cli ask`), the other 13 remain available for manual exploration but not promoted in the skill.

Hot/Rising are no longer "out" — they are fan-out sources contributing to index diversity. Their non-reproducibility is unproblematic because the meta-tool shifts reproducibility to the RAG-search layer (same index → same query → same ranking, index drift controlled by timely re-indexing).

Three small code adjustments that will be needed later (not this session):
- `DEPTH = 5` in `get_post_comments.py` must become configurable (per arg in the workflow), so the meta-tool can use DEPTH=3.
- `MIN_SCORE = 3` likewise — maybe higher (5-10) for the meta-tool.
- Possibly a new internal module `src/reddit/orchestration.py` with the `ask_workflow()` that orchestrates fan-out + aggregation. Plus a new CLI subcommand `ask`. Plus an interface to the RAG system (probably via `rag-cli` subprocess call or direct import if both repos are local).

## Eval Methodology Is Settled

We fully align with `decisions/eval01_methodology.md (RAG)`. Concretely:

- **Ground-truth schema**: identical to RAG's `expected_chunks` schema, except the source is not a PDF but a Reddit Markdown aggregation. `expected_chunks: [{document: "reddit_query_<hash>.md", chunk_index: N, identifying_quote: "..."}]`. Reddit-specific: the aggregation MD is created at eval-run time from the fresh fan-out fetch.
- **Curation**: curator poses a question, runs the meta-tool once manually, identifies in the MD which chunks contain the "correct" answer, notes them as ground truth. Strict-construction becomes applicable again because the source is now the fan-out collection CHOSEN BY THE CURATOR, not "all Reddit threads about X".
- **Metrics**: `snippet_recall` (primary — does top-K contain the `identifying_quote`?), `Recall@K` chunk-level, `NDCG@K`, `doc_recall` (at post level as diagnostic: did the expected post come out of the fan-out at all?).
- **Drift detector**: before every eval run, the fan-out collection is freshly regenerated and the `identifying_quote` must exist as a substring in the fresh chunks. If not: either Reddit deleted/edited the post/comment (handleable as "target stale, refresh") or the fan-out pattern changed (handleable as "sample changed, new targets needed").

Reddit-specific drift source that doesn't exist in RAG: **Reddit search ranking is not deterministic over long time spans**. Today `get_top_posts month --limit 20` for r/X delivers one list, in 4 weeks a different one because the month window moves. To keep our eval targets stable, we must either (a) periodically re-curate (every ~2-4 weeks a refresh run of the ground truth), (b) fix a per-target time anchor (e.g. "this eval batch was curated on date D, we accept posts older than D-Δ, ignore newer ones during the eval run") or (c) focus on time-stable targets (`get_top_posts --time-filter year` instead of `month`).

Current tendency: (a) — periodic re-curation, every 4 weeks. More work but simple and honest, no eval-drift magic.

## Open Implementation Decisions

For a later session, not this one:

- **Tmp-collection lifecycle.** Fresh collection per query or one growing collection with dedup by post_id. MVP: fresh per query, simple to reason about. Optimization later if latency or storage costs become a concern.
- **Aggregation-MD format.** Which metadata as header per post, how to represent comment hierarchy (flat vs indented), how to preserve comment IDs so the RAG-search output can be linked back to the original Reddit URLs.
- **RAG-index parameters for Reddit content.** Chunk size and overlap must differ from academic papers. Reddit comments are often <500 chars, academic papers have dense running text. Proposal: chunk size 384, overlap 64. But this is evidence-gated, needs a small sweep once the meta-tool is standing.
- **Rerank yes/no for Reddit content.** The rerank layer is calibrated for the academic domain. It might perform differently on Reddit. MVP: start with rerank like other collections, eval shows whether it helps.
- **Output format.** What does the user see at the end? List of top-K chunks with permalink back to Reddit (deterministic, direct RAG-search output), or a Sonnet-synthesized summary with citations? MVP would be (1) deterministic — clean eval integration, easy to debug, a Sonnet layer on top can come later if the need arises.

## What This Session Settled

The OldThemes iteration on the eval suite is concluded. The direction stands. Implementation will be its own session (or several) — the dev/ probe pattern is likely the right entry point, src/ is touched only once the dev/ probe tool empirically shows it works.

For the next eval session (whenever that is): first a dev/ probe implementation of the `ask` workflow (fan-out + aggregation), with a hardcoded subreddit set for a test domain (e.g. Claude/AI tools), against the example question `"What does /btw command do in Claude Code?"` from the first iteration. If the aggregation collects the original target post (`1tfjja8` with the identifying_quote about `/btw`), the architecture concept is validated. Then the RAG-indexing layer, then the larger eval suite with 10-20 curated queries.

## Sources

- `decisions/OldThemes/retrieval01_post_search/2026-05-26_initial_scope.md` (first iteration, preceding this pivot)
- `decisions/eval01_methodology.md (RAG)` — eval methodology we adopt 1:1
- `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)` — relevance-by-construction argument
