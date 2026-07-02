# Reddit Eval Suite — Initial Scope (2026-05-26)

First session on eval-suite conception. Methodology is adapted from the RAG eval suite. No implementation in this session — pure scope clarification and tool reduction.

## Model — RAG Eval Suite

Architecture in `decisions/eval01_methodology.md (RAG)` + process in `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)`:

- **Relevance-by-construction** — queries are formulated FROM specific source chunks. Relevance is an input datum, not an approximation problem. No LLM judge needed.
- **Ground-truth schema** (RAG) — per query: `query`, `type`, `expected_documents`, `expected_chunks: [{document, chunk_index, identifying_quote}]`, `expected_snippets`.
- **Metrics** — `snippet_recall` (sanity check), `Recall@K` chunk-level, `MRR@K`, `NDCG@K` (primary discriminator), `doc_recall` (diagnostic).
- **Drift detector** — before every eval run, `identifying_quote` is verified as a substring in the expected `(collection, document, chunk_index)`. On mismatch: eval aborts, no silent metric decay.
- **Anchor tool** — the eval runner throws queries against exactly ONE retrieval workflow (search_hybrid). One tool pipeline, controlled variants via `--override`/`--sweep`.
- **Trade-off made explicit** — the strict-constructive definition is precision-oriented. Other chunks with the same information do NOT count as relevant, only the original source chunk. Suited for "does the system reach the expected source?", not for "does the system find all content-matching passages?".

## Reddit Transfer — Conceptual Mapping

| RAG Concept | Reddit Equivalent |
|---|---|
| Source document (MD) | Reddit thread (post + comments) |
| Chunk within document | Single comment or post body |
| `chunk_index` | `comment_id` (or post body as "id=post_id") |
| `identifying_quote` | Literal substring from the specific comment/post body |
| `expected_documents` | `expected_subreddits` + `expected_post_ids` |
| `expected_chunks` | `expected_targets: [{subreddit, post_id, comment_id?, identifying_quote}]` |

`comment_id?` because an eval target can be either a post body or a specific comment.

## Tool-Reduction Discussion (what stays, what goes)

**Out — Class 4 (Write & Communication) entirely:**

`reply_to_post`, `reply_to_comment`, `delete_comment`, `get_inbox` — the eval suite is a read-only retrieval test, no write actions. Inbox is a personal mail flow, not eval material.

**Phase distinction Curation vs Execution (central, not trivial):**

Hot and Rising are not reproducible against a query (Reddit's proprietary algorithms for trending and early traction). They therefore cannot be an anchor in the **execution phase** — an eval that says "call `get_hot_posts r/X`" would deliver a different result next week, which is not measurable.

But they are essential **curation-phase** tools: precisely because they surface what is currently being discussed or emerging early, they are how the curator DISCOVERS interesting threads. A thread found via `get_hot_posts` is initially just a discovery source — the curator then formulates a query that should be able to retrieve this thread VIA OTHER TOOLS. The eval then measures the retrieval path, not the discovery.

This gives the clean separation:

- **Curation phase (human+Claude as curator, one-off when building the ground truth):** all 10 read tools usable including Hot/Rising/Top/New/Search/User-Listings/get_post_comments. The goal is discovery, not reproducibility.
- **Execution phase (automatic during the eval run, reproducible hundreds of times):** only tools that give a deterministic answer for a fixed input. Hot/Rising drop out because they are time-dependent and algorithmically black-box. Top and New are listing-deterministic (score ranking resp. chronology), search tools are query-deterministic (same query → same Reddit search-ranker answer, modulo Reddit-side updates).

**Curation tool set (everything):** `search_subreddits`, `search_posts`, `search_subreddit`, `get_hot_posts`, `get_top_posts`, `get_rising_posts`, `get_new_posts`, `get_user_posts`, `get_user_comments`, `get_post_comments`.

**Execution-anchor candidates:** `search_posts`, `search_subreddit`, `get_top_posts`, `get_new_posts`. Plus `get_post_comments` as a drift-detection tool (not an anchor).

**Curation metadata as eval input:** for every query we note not only the ground truth but ALSO the curation path — which tool did I use to find the thread, with which args. This information becomes interesting later: if a thread was only found via Hot, the eval task "can our search anchor find this thread with a plausible query?" is a real pipeline question (does our search tool have it on its radar?).

**In — semantically measurable:**

- `get_top_posts` — highest upvotes within time_filter (`day`/`week`/`month`/`year`/`all`). Clear rule: score ranking.
- `get_new_posts` — chronologically descending by `created_utc`. Clear rule.

Both are listings without a query — useful for eval targets of the form "the highest-rated post in r/X from the last month about topic Y" (though "about topic Y" is not itself filtered by the tool — the eval curator picks subreddits such that the topic is given).

**Debate — Class 1 (search_subreddits) and Class 2 (post search):**

`search_subreddits` finds COMMUNITIES, the others find POSTS. Different output domain.

- Eval curation phase (before the eval, when building the ground truth): `search_subreddits` is useful for the research question "in which subreddit is there discussion about topic Z?" Not part of eval execution.
- Eval execution phase (during the eval run against the queries): `search_subreddits` is not the retrieval test. Not called if the curator already fixed the subreddit during GT creation.

Open user question: whether `search_subreddits` AND `search_posts` should be grouped as a "discovery class" — but they are semantically different (communities vs. posts) and used in different phases. Tendency: keep them separate, both allowed in curation phase, execution phase only a subset.

**In — query-based search (for execution phase as a possible anchor):**

- `search_posts` — global Reddit search, query-based. Sort: `relevance`/`hot`/`top`/`new`/`comments`.
- `search_subreddit` — search within a specific subreddit, otherwise identical to `search_posts`.

Both have `relevance` as Reddit's search algorithm — also a black box (Reddit's internal search ranker), but unlike `hot`/`rising` the search result is value-based on a query, hence reproducible against the same query. Measurable in the sense of "does the query return post X at rank ≤K?".

**In — deep-dive target:**

- `get_post_comments` — fetches the full thread including comment tree for a specific `(subreddit, post_id)`. This is NOT retrieval — it is data inspection AFTER retrieval. Needed for eval evaluation (verifying that the `identifying_quote` actually appears in the expected comment/post body, similar to RAG's drift detector).

**In — user-scoped (debate):**

- `get_user_posts`, `get_user_comments` — user-focused listings. Eval use case: "user U made a post about X" or "user U's comment style on topic Y". Niche compared to general post retrieval. Tendency: allowed in curation phase, execution phase only if an explicit user-eval class exists.

## Anchor Question (open, decides toolset for execution)

Which tool is the ONE retrieval workflow analogous to RAG's anchor (search_hybrid)?

Three candidates depending on eval class:

1. **`search_posts` (global) or `search_subreddit` (scoped)** — if the eval has the form "this query should return post X". Classic retrieval test, output ranking measurable against `expected_post_ids`.
2. **`get_top_posts` / `get_new_posts`** — if the eval has the form "the highest-rated (or newest) post in r/X from period T should be post X". Listing-based test, more deterministic than search.
3. **Both in parallel** — different query classes need different tools. Class-A queries run against search, Class-B queries run against listings.

Currently undecided — will become clear with the first batch of example queries.

## Ground-Truth Schema (Proposal, Reddit Variant)

```json
{
  "query": "How do you solve X with Y?",
  "type": "factual",
  "discovery": {
    "tool": "get_hot_posts",
    "args": {"subreddit": "python", "limit": 25},
    "note": "Found while browsing hot — top-rated comment was clear answer"
  },
  "anchor_tool": "search_subreddit",
  "anchor_args": {"subreddit": "python", "query": "X with Y", "sort_by": "relevance", "time_filter": "all"},
  "expected_subreddits": ["python"],
  "expected_post_ids": ["1abc2de"],
  "expected_targets": [
    {
      "subreddit": "python",
      "post_id": "1abc2de",
      "comment_id": "j6kf3xy",
      "identifying_quote": "the cleanest way is to use X.y(z) which handles the edge case"
    }
  ]
}
```

- `discovery` documents how the curator found the thread (curation metadata, not part of the reproduction logic) — valuable for the question "would our execution anchor have found this too without the discovery path?".
- `anchor_tool` + `anchor_args` make the eval test deterministically reproducible. Anchor differs from discovery — discovery may be Hot/Rising, anchor may not.
- `expected_targets` is the list of "constructive sources" — what the curator fixed as ground truth.
- `comment_id` is optional (None if the target is a post body).
- `identifying_quote` is the literal substring for the drift detector.

Multiple targets per query allowed (analogous to `expected_chunks` in RAG): if the answer to a query is spread across multiple comments or exists in multiple threads.

## Trade-off Made Explicit (analogous to RAG)

Strict-constructive definition: another comment containing the same answer does NOT count as a hit, only the one marked by the curator. This is precision-oriented ("does the tool find the specific source intended by the curator?"), not recall-oriented at the content level ("does the tool find ALL relevant threads?"). Suited for tool-pipeline eval, not for "is Reddit's search overall good".

Especially relevant for Reddit: the same question is discussed in many subreddits/threads, with different answers. Strict-constructive means we evaluate "does the chosen thread come out on top?" — not "does the tool cover the whole discussion spectrum?". Deliberate narrowing.

## Metrics (Proposal, Adopted from RAG)

- `post_recall@K` — analogous to `doc_recall`, is `expected_post_ids` in the top-K results?
- `target_recall@K` — analogous to chunk-level `Recall@K`, are the `expected_targets` (post_id + comment_id) in the top-K results? (Note: `search_posts`/`search_subreddit` return posts, not comments — so `target_recall` reduces to post-level for search tests. Comment-level becomes relevant only when the anchor is `get_post_comments`.)
- `MRR@K` — position of the first `expected_post_id` in top-K.
- `NDCG@K` — ranking quality, primarily for sweep comparisons (when doing floor/ceiling sweeps).
- `quote_match` (sanity check, analogous to `snippet_recall`) — is `identifying_quote` a substring in the expected post body or comment body?

## Drift Detector (analogous to RAG)

Before every eval run: for every `expected_target`, do a `get_post_comments(subreddit, post_id)`, verify that `identifying_quote` appears as a substring in the expected comment body (or post body when comment_id is None). If not: the post was edited/deleted, the comment was deleted, or the wording changed — eval aborts and reports which targets are stale.

Reddit-specific complication: posts and comments can be edited or deleted by users (shows up as `[deleted]` / `[removed]`). The drift detector must handle this — a deleted-detection is valuable eval-hygiene info.

## Floor/Ceiling Discussion (deferred)

Not decided now. Current values (see `DOCS.md`, `client.py`):

- Listing limits: floor=10, ceiling=100 (MAX_LIMIT)
- search_subreddits: floor=5, ceiling=100
- get_post_comments: floor=25, ceiling=500 (COMMENTS_MAX_LIMIT)
- get_inbox: floor=10, ceiling=100 (INBOX_MAX_LIMIT)
- get_post_comments: DEPTH=5 hardcoded, MIN_SCORE=3 hardcoded

For eval tuning later. Work with defaults for now.

## Open Questions

- **Anchor tool**: search_posts vs. search_subreddit vs. get_top_posts vs. get_new_posts as the central eval endpoint. Probably different per query class, so multiple eval suites? Or one suite with `anchor_tool` as a per-query field?
- **Query classes**: factual / opinion / tutorial / debate / user-style — which classes make sense in the Reddit eval? Must all be covered?
- **Curation workflow**: who/how produces the ground-truth queries? Manually by reading threads + question formulation? Presumably yes, analogous to RAG's manual 17-query batch.
- **Scope of the initial batch**: 10 queries? 20? What is the right batch size for an MVP eval to assess pipeline behavior?
- **Subreddit coverage**: cover all 27 ALLOWED_SUBREDDITS or only the ones dominant in the eval use case? Tendency: curation steers itself through query selection.
- **search_subreddits in execution**: yes/no. If yes, own eval class with `expected_subreddit_names` as target. If no, curation-tool only.
- **Time-filter drift**: `get_top_posts month` is a sliding window. Eval reproducibility requires the answer to be stable within the window — the drift detector must check whether `expected_post_ids` are still within the expected window.

## Next Steps

1. Fix the anchor tool (or concretize a multi-anchor strategy) based on the first query examples
2. Manually create a first batch of 5-10 example queries, fill in GT — analogous to RAG's manual 17-query set
3. Validate the ground-truth schema (see above) in concrete JSON — think through edge cases (deleted comments, multi-thread answers)
4. Finally decide tool reduction (which stay in execution phase, which are curation-only)
5. Eval-runner script design (analogous to `dev/retrieval/A_retrieval_eval.py` in RAG)

Implementation: nothing in this session. Source code stays untouched.

## Sources

- `decisions/eval01_methodology.md (RAG)` — RAG eval methodology Current State
- `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)` — methodology process
- `decisions/OldThemes/eval_suite/process_2026-05-10.md (RAG)` — iteration that led to the harness
- `dev/retrieval/A_retrieval_eval.py (RAG)` — eval-runner reference implementation
- `dev/retrieval/queries_test_db.json (RAG)` — ground-truth schema reference
