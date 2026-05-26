# dev/subreddit_discovery/

## Problem

The `reddit-cli ask` meta-tool needs a Subreddit-Discovery step before subreddit-restricted search to avoid the noise of global `search_posts`. The production wrapper `src/reddit/search_subreddits.py` calls only `/subreddits/search` (full-text title+description) and returns 0 or crashes for most queries in the 7-query test set. The empirical question: which Reddit API endpoint (or combination) actually delivers usable subreddit candidates for our query types?

No fix in production code — that decision is downstream of this investigation. Reference: `decisions/OldThemes/eval_suite/2026-05-26_meta_tool_indexing_findings.md`.

## Investigation

### Code Analysis

- `src/reddit/search_subreddits.py:24` — wraps `GET /subreddits/search.json`, default sort=relevance, limit≤100.
- `src/reddit/search_subreddits.py:52` — formatter crash: `f"Subscribers: {s.get('subscribers', 0):,}"` raises when `subscribers` is `None` (not absent) — explains CRASH entries in `dev/api_limits/01_probe_payload_reports/2026-05-26_max_payload.md`.
- Direct-API pattern: `dev/api_limits/03_inspect_full_post_body.py` shows how to bypass `src/reddit/` formatters (inline constants, raw `requests.get`).

### External Research

| Source | Result | Relevance |
|--------|--------|-----------|
| Reddit API Endpoints.md (RAG: `Reddit_reference`) | Three distinct endpoints for subreddit discovery: `/subreddits/search`, `/api/search_reddit_names`, `/api/subreddit_autocomplete_v2` | Each has different match semantics — production wrapper uses only the full-text one, weakest for single-word community-name queries |

### Hypotheses

| Hypothesis | Status | Evidence |
|------------|--------|----------|
| `/subreddits/search` is poor for single-word community-name queries (matches description text, misses obvious name matches) | Unverified — probe ran; review report | Payload-probe results from previous session: `claude`/`fastapi` returned 0 or crashed via CLI wrapper |
| `/api/search_reddit_names` (name-prefix) is the right tool for single-word queries like `claude`, `fastapi` | Unverified — probe ran; review report | Doc spec: "Subreddits whose names begin with query will be returned" |
| `/api/subreddit_autocomplete_v2` returns subscriber-ranked top hits — good for picking 3–5 best candidates | Unverified — probe ran; review report | Doc spec: fuzzy match, typo correction, subscriber-ranked |
| Multi-word topic queries (`context window`, `/btw`) yield empty across all three endpoints | Unverified — probe ran; review report | These are post-topic terms, not community names |
| Term-splitting multi-word queries to single terms recovers candidates via prefix endpoints | Unverified — probe ran; review report | — |
| Oberbegriff-based discovery (broader umbrella term as `/subreddits/search` query) yields higher signal-to-noise in top-20 than literal-query discovery from probe 1 | Unverified — probe ran; review report | Probe 1 showed literal queries deliver 100–269 unique subs heavily contaminated by homonym noise (Tokio Hotel for "tokio", Claude Giroux for "claude") |
| Reddit's native relevance order from `/subreddits/search` delivers cleaner top-20 signal than subscriber-sort | Unverified — probe ran; review report | Probe 2 result: subscriber-sort filled top-10 with mega-subs (r/funny, r/AskReddit, r/Showerthoughts) for queries like `fastapi`/`machine learning`/`tshirts socks`, burying the actual topic communities below rank 14 or entirely out of top-20 |

## Scripts

### 01_probe_endpoint_compare.py

Direct-API probe against three subreddit-discovery endpoints (`/subreddits/search`, `/api/search_reddit_names`, `/api/subreddit_autocomplete_v2`) for the 7 standard test queries plus term-splits for multi-word queries. 48 calls total, 1s sleep between calls.

Bypasses `src/reddit/search_subreddits.py` formatter to avoid the known None-subscribers crash. Records per call: HTTP status, latency, returned count, per-result `(display_name, subscribers, description_preview, nsfw)`.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/01_probe_endpoint_compare.py
```

Writes report to `dev/subreddit_discovery/01_probe_endpoint_compare_reports/<YYYY-MM-DD>_initial.md`.

### 02_probe_oberbegriff_top20.py

Single-endpoint probe — `/subreddits/search` only — using Oberbegriff (broader umbrella term) instead of the literal user query as search input. 7 calls (one per query), sorted by subscribers descending, top-20 captured per query. Tests whether umbrella-term discovery cleans up the noise that literal-query discovery produced in probe 1.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/02_probe_oberbegriff_top20.py
```

Writes report to `02_probe_oberbegriff_top20_reports/<YYYY-MM-DD>_initial.md`.

### 03_probe_native_relevance_top20.py

Identical to `02_probe_oberbegriff_top20.py` except: no subscriber re-sort. Takes the first 20 items from `/subreddits/search` in Reddit's native relevance order. Tests whether Reddit's internal ranking gives cleaner top-20 than our post-hoc subscriber sort.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/03_probe_native_relevance_top20.py
```

Writes report to `03_probe_native_relevance_top20_reports/<YYYY-MM-DD>_initial.md`.
