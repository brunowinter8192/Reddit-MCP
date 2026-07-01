# dev/subreddit_discovery/

## Problem

The `reddit-cli ask` meta-tool needs a Subreddit-Discovery step before subreddit-restricted search to avoid the noise of global `search_posts`. The production wrapper `src/reddit/search_subreddits.py` calls only `/subreddits/search` (full-text title+description) and returns 0 or crashes for most queries in the 7-query test set. The empirical question: which Reddit API endpoint (or combination) actually delivers usable subreddit candidates for our query types?

No fix in production code — that decision is downstream of this investigation. Reference: `decisions/OldThemes/retrieval01_post_search/2026-05-26_meta_tool_indexing_findings.md`.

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
| Two-endpoint dedup (search + autocomplete_v2) with native order + no subscriber sort delivers the converged production architecture | Validated — probes 1-3 + reference impl in 04_*.py | See `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md` |
| Content search via `/r/<sub>/search` inside manually-picked subs delivers usable post-recall after dedup (≥ N unique posts per query) for end-user content needs | Unverified — probe ran; review report | — |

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

### 04_final_two_endpoint_dedup.py

Reference implementation of the converged discovery architecture (two sequential API calls + dedup + top-N). Calls `/subreddits/search` (topic results, native order) and `/api/subreddit_autocomplete_v2` (name-prefix safety net), dedup-merges by `display_name.lower()`, outputs top-10 with `source` tag ("topic" | "name" | "both"). Functions as both proof-of-concept and the model for future production code in `src/reddit/search_subreddits.py`. 14 calls total (7 queries × 2 endpoints).

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/04_final_two_endpoint_dedup.py
```

Writes report to `04_final_two_endpoint_dedup_reports/<YYYY-MM-DD>_initial.md`.

### 05_probe_content_search.py

Final pipeline-validation probe — runs content-search inside manually-picked subs from `picked_subs.md` (hardcoded), dedup posts by `id`, reports per-query yield and top-10 by score. Closes the discovery → content loop empirically. 25 calls total (one per picked sub across 7 queries). Uses `/r/<sub>/search.json` with `restrict_sr=true`.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/05_probe_content_search.py
```

Writes report to `05_probe_content_search_reports/<YYYY-MM-DD>_initial.md`.

### 06_api_anomaly_probe.py

Variant matrix probe to isolate the cause of 0-result anomalies found in Probe 5. Tests 4 anomaly cases (sub × query pairs that returned 0) across 7 param/UA variants each, plus 1 control case (V1 only). 29 calls total. Variants: V1 Probe-5 baseline, V2 drop `type=link`, V3 drop `restrict_sr=true`, V4 drop both, V5 query mutation (slash-strip / quote / term-split), V6 browser UA, V7 V4+browser UA.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/06_api_anomaly_probe.py
```

Writes report to `06_api_anomaly_probe_reports/<YYYY-MM-DD>_initial.md`.

### 07_pool_dump_for_eyeball.py

Full post-pool dump for all 7 queries across the manually-picked subs from `picked_subs.md`. Generates one MD per query (7 total) containing every post in the pool sorted by score desc, as per-post blocks: sub, score, comments, upvote_ratio, age_days, permalink, full selftext (no truncation). Filters out posts with no body (link/image posts) — only text posts with non-empty selftext are included. Exposes `[gh: N]` and `[media: ...]` markers per post for filter-relevance: `[gh: N]` counts unique GitHub URLs in selftext; `[media: ...]` identifies attached images/video/links (image, video, self+attached, link:domain). Enables human eyeball-selection of the 10 most relevant posts per query, from which a reduction heuristic (score-threshold, combined-metric, per-sub-quota) will be derived. 25 calls total (V1 baseline params, identical to Probe 5). Dedup by post ID within each query.

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/07_pool_dump_for_eyeball.py
```

Writes 7 reports to `07_pool_dump_for_eyeball_reports/<query_slug>_<YYYY-MM-DD>.md`. Slugs: `claude`, `fastapi`, `btw`, `context_window`, `machine_learning`, `rust_async_tokio`, `tshirts_socks`.

### 08_layer4_top5_per_sub.py

Layer-4 validation probe against `eyeball_test_suite.md`. For each of 10 test tuples, fetches the Reddit relevance top-5 in each of the 4 claude-Subs (r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude) with `limit=5, sort=relevance`. Gold-post is marked ⭐ when it appears in the top-5. Outputs one MD per tuple (10 total) with all 4 subs × 5 posts, plus `[gh: N]` / `[media: ...]` markers inherited from Probe 7. 40 calls total (10 tuples × 4 subs). Answers: "Does the L4 query surface the gold post at top-5 in the expected sub?"

Usage (from worktree root):

```bash
/path/to/.venv/bin/python dev/subreddit_discovery/08_layer4_top5_per_sub.py
```

Writes 10 reports to `08_layer4_top5_per_sub_reports/tupel_<N>_<slug>_<YYYY-MM-DD>.md`.

### 09_garbage_filter_probe.py

Topic-independent structural garbage filter pipeline applied to the 200 posts from Probe 8. No API calls — parses the 10 existing MDs. Applies 8 filters in tier-order (F1A: no-body marker; F2A: upvote_ratio < 0.70; F2B: score < 5 AND comments < 5; F3A-F3D: title regex patterns; F4A: title-hash crosspost dedup within tupel). First-fires rule: each post is labeled by the first matching filter. Measures True-Positives (garbage correctly dropped) and False-Positives (USEFUL/PARTIAL falsely dropped) against the 200-post ground-truth from `eyeball_classification_report.md`.

Usage (from worktree root):

```bash
python3 dev/subreddit_discovery/09_garbage_filter_probe.py
```

Writes report to `09_garbage_filter_probe_reports/2026-05-27_initial.md`.
