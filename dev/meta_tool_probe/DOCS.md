# dev/meta_tool_probe/

## Purpose

End-to-end probe suite for the planned `reddit-cli ask` meta-tool. Each script in this directory runs a full pipeline pass: fetch posts from Reddit's raw API → write per-post Markdown → index into an ephemeral RAG collection → search → report. Goal is empirical measurement of what the meta-tool's actual pipeline looks like at different fetch volumes, with timing per stage so bottlenecks are visible.

## Modules

### 01_index_and_search.py (362 LOC)

**Purpose:** Five-stage end-to-end probe for one query across all 5 `search_posts` sort modes. Fetches posts directly from Reddit's `/search.json`, strips to 10 fields, writes per-post Markdown, indexes into a temporary RAG collection via `workflow.py index-dir --force`, runs `rag-cli search_hybrid`, and writes a structured report. `LIMIT` constant controls posts per sort mode (set low for timing characterisation, high for recall evaluation). Emits `[TIMING]` lines to stdout before/after each stage.

**Reads:** `QUERY`, `SORT_MODES`, `LIMIT` module-level constants; Reddit `/search.json` API via `requests`; `workflow.py` stdout for chunk count; `rag-cli search_hybrid` stdout for search results.
**Writes:** Per-post MDs to `/tmp/reddit_meta_probe_<unix_ts>/` (NOT committed); same MDs copied to `$RAG_ROOT/data/documents/reddit_meta_probe/` (NOT committed, ephemeral); report MD to `01_index_and_search_reports/<YYYY-MM-DD>_<query-slug>.md` (IS committed).
**Called by:** Manual invocation only. Must be run with the Reddit project's `.venv` Python (has `requests`).
**Calls out:** `requests` (external, Reddit project `.venv`); `workflow.py index-dir` via subprocess (RAG project); `rag-cli` via subprocess (RAG project).

---

### 02_index_5_per_sub.py (354 LOC)

**Purpose:** Five-stage end-to-end probe for one L4-query across 4 hardcoded subreddits (`ClaudeAI`, `ClaudeCode`, `Anthropic`, `claude`), limit=5 per sub. Measures per-stage wall-clock timing for the production-direction pipeline: per-sub fetch (`/r/<sub>/search.json sort=relevance`) → F4A title-hash crosspost dedup (keep highest-score on collision) → per-post Markdown → index into persistent `reddit_posts` RAG collection → `rag-cli search_hybrid` smoke → report. Hardcoded to Tupel 1 of `eyeball_test_suite.md` (query: `claude code workflow tips`, gold post `1oivjvm`).

**Reads:** `QUERY`, `SUBS`, `LIMIT`, `COLLECTION`, `GOLD_POST_ID` module-level constants; Reddit `/r/<sub>/search.json` API via `requests`; `workflow.py` stdout for chunk count; `rag-cli search_hybrid` stdout for search results.
**Writes:** Per-post MDs to `/tmp/reddit_posts_probe_<unix_ts>/` (NOT committed); same MDs copied to `$RAG_ROOT/data/documents/reddit_posts/` (NOT committed, collection is persistent and re-purged each run); report MD to `02_index_5_per_sub_reports/<YYYY-MM-DD>_<query-slug>.md` (IS committed).
**Called by:** Manual invocation only. Must be run with the Reddit project's `.venv` Python (has `requests`).
**Calls out:** `requests` (external, Reddit project `.venv`); `workflow.py index-dir` via subprocess (RAG project); `rag-cli` via subprocess (RAG project).

## Usage

### 01_index_and_search.py

```bash
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
    dev/meta_tool_probe/01_index_and_search.py
```

Edit `LIMIT` in the constants block to control fetch volume:
- `LIMIT = 5` → ~20 deduped posts, ~119 chunks, ~130s total (indexing dominates)
- `LIMIT = 100` → ~400+ deduped posts, ~2500 chunks, estimated ~25–30 min total

### 02_index_5_per_sub.py

```bash
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python \
    dev/meta_tool_probe/02_index_5_per_sub.py
```

All parameters hardcoded (`QUERY`, `SUBS`, `LIMIT=5`, `COLLECTION`, `GOLD_POST_ID`). No flags.

## CLI Flags

None for either script. All parameters are module-level constants.

## Expected Output

### 01_index_and_search.py

Console (with `[TIMING]` lines):
```
[TIMING] Stage 1 fetch: start
=== Stage 1: Fetch (5 modes, limit=5) ===
  relevance: N returned, N new → N unique total
  ...
[TIMING] Stage 1 fetch: done in X.XXs
[TIMING] Stage 2 write_markdown: start
...
[TIMING] Stage 3 index: done in X.XXs   ← bottleneck: dense embedding per chunk
[TIMING] Stage 4 search: done in X.XXs
Done. Report: dev/meta_tool_probe/01_index_and_search_reports/<date>_<slug>.md
```

Report MD (`01_index_and_search_reports/<YYYY-MM-DD>_<query-slug>.md`):
- Run Configuration (query, sort modes, limit, pipeline description)
- Fetch Stats (dedup count, selftext distribution, total bytes)
- Indexing Stats (duration, files, chunks, avg chunks/post)
- RAG Search Results top-12 (score, source post metadata, full chunk content)
- Distinct Post Coverage table
- Observations (score range, diversity, ground-truth post presence)

### 02_index_5_per_sub.py

Console (with `[TIMING]` lines):
```
[TIMING] Stage 1 fetch: start
=== Stage 1: Fetch (4 subs, limit=5 each) ===
  r/ClaudeAI: N returned, N new → N unique IDs total
  ...
  F4A dedup: 20 unique IDs → N survivors (N dropped by title-hash)
[TIMING] Stage 1 fetch: done in X.XXs
...
[TIMING] Stage 3 index: done in X.XXs   ← bottleneck
[TIMING] Stage 4 search: done in X.XXs
Done. Report: dev/meta_tool_probe/02_index_5_per_sub_reports/<date>_<slug>.md
```

Report MD (`02_index_5_per_sub_reports/<YYYY-MM-DD>_<query-slug>.md`):
- Run Configuration (query, subs, limit, pipeline description)
- Stage Timings table (fetch / md-write / index / search / report)
- Fetch & Dedup Stats (pre-dedup total / unique IDs / after F4A / dropped count)
- Indexing Stats (files, chunks, avg chunks/post)
- Gold-Post Check (`1oivjvm` in fetched set?)
- RAG Search Results top-12 table (rank / score / document / post title)
- Observations (score range, avg, gold-post ranks, diversity)

## Known Findings

### 01 (2026-05-26, LIMIT=5, query: `context window claude code`)

**Timing (20 posts, 119 chunks):**

| Stage | Duration |
|---|---|
| Stage 1 fetch (5 API calls + 1s sleep each) | 10.68s |
| Stage 2 write markdown (20 files) | ~0s |
| Stage 3 index (chunk + embed 119 chunks) | 128.3s |
| Stage 4 search (rag-cli search_hybrid) | 3.45s |
| Stage 5 report | ~0s |

**Indexing is the bottleneck** — 128s for 20 posts / 119 chunks (avg 6.0 chunks/post, ~1.08s/chunk embedding latency on Qwen3-8B). Scales linearly: 400 posts ≈ 2400 chunks ≈ ~43 min. This rules out synchronous per-request indexing for the meta-tool at limit=100; pre-indexing or batch-async required.

**Search quality (LIMIT=5, small collection):** 12 results from 7 distinct posts. Score cliff between results 6 and 7 (0.973 → 0.804) and again between 7 and 8 (0.804 → 0.298) — results 8–10 are near-duplicate chunks of posts already ranked 2–4. Implicit ground-truth post `1tfjja8` not in collection (not fetched at LIMIT=5) and therefore absent from results — expected.

**`relevance` mode returned 0 posts at LIMIT=5** — API returned empty for this query/mode/limit combination. Not a script bug; confirmed by per-mode count in stdout. Needs verification at higher limits.

### 02 (2026-05-28, 4 subs × limit=5, query: `claude code workflow tips`)

**Timing (17 posts after F4A, 69 chunks):**

| Stage | Duration |
|---|---|
| Stage 1 fetch (4 API calls + 1s sleep each) | 6.38s |
| Stage 2 write markdown (17 files) | ~0s |
| Stage 3 index (chunk + embed 69 chunks) | 76.59s |
| Stage 4 search (rag-cli search_hybrid) | 3.89s |
| Stage 5 report | ~0s |

**Dedup:** 20 fetched (5 per sub, all unique IDs) → 17 after F4A title-hash (3 crossposts dropped).

**Indexing is the bottleneck** — 76.6s for 17 posts / 69 chunks (avg 4.1 chunks/post, ~1.11s/chunk embedding latency). Consistent with 01-probe baseline (~1.08s/chunk). Extrapolation: 4 subs × limit=100 = ~1400 posts → ~900 chunks → ~17 min indexing.

**Gold post `1oivjvm`:** fetched (rank 1 in r/ClaudeAI results), indexed as `ClaudeAI__1oivjvm.md` (27 chunks — highest in batch), appears at search ranks 2, 3, 7. Score range very tight: 0.9981–0.9999.
