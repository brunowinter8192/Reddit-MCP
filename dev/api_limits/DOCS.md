# dev/api_limits/

## Purpose

Probe suite that measures actual payload sizes, item counts, latencies, and crash behavior for Reddit-CLI's 10 read-only tools against a curated input stack. Re-run when any tool's output format or API behavior changes, or when fan-out budgets for the planned `reddit-cli ask` meta-tool need refreshing. Findings directly inform Fan-out sizing and tool-exclusion decisions for that meta-tool — see `decisions/OldThemes/eval_suite/2026-05-26_pivot_to_meta_tool.md`.

## Modules

### 01_probe_payload.py (345 LOC)

**Purpose:** Sequential probe of 10 read-only reddit-cli tools across a curated input stack (7 queries × 5 subreddits × 3 users × 3 posts × 4 comment-filter variants ≈ 66 calls). Captures returned-count, output-size, latency, and crashes per call. Sleeps 1s between calls as rate-limit cushion.

**Reads:** Module-level constants (`QUERIES`, `SUBREDDITS`, `USERS`, `POSTS`, `COMMENT_FILTER_VARIANTS`); reddit-cli output via subprocess.
**Writes:** Timestamped report MD to `01_probe_payload_reports/<YYYY-MM-DD>_max_payload.md` (committed).
**Called by:** Manual invocation only.
**Calls out:** `re`, `statistics`, `subprocess`, `sys`, `time`, `datetime`, `pathlib` — all stdlib, no external dependencies.

## Usage

```bash
python3 dev/api_limits/01_probe_payload.py
```

Runs sequentially through ~66 reddit-cli calls. Total wallclock ~3–4 minutes (~1.5s avg latency per call + 1s sleep between). Reddit's 60-calls/minute rate limit is respected by the per-call sleep.

## CLI Flags

None. Test inputs are module-level constants — edit `QUERIES`, `SUBREDDITS`, `USERS`, `POSTS`, or `COMMENT_FILTER_VARIANTS` at the top of the script to change the input stack.

## Expected Output

- Console: per-tool progress line as the probe runs (`probe_search_posts ...`), then per-input result lines (`q='claude': 96 (1.91s)`)
- `01_probe_payload_reports/<YYYY-MM-DD>_max_payload.md`: full report with summary table per tool, per-call detail table per tool, verified findings section, and Meta-Tool fan-out implications

The report is the persistent artifact. Re-running on a different date produces a new timestamped report alongside existing ones — historical comparison is part of the design.

## Known Findings (from 2026-05-26 run)

Three structural Reddit-API/CLI characteristics verified by this probe:

1. **`get_rising_posts` API-capped at 25** — all 5 calls with `--limit 100` returned ≤ 25 (max 25). Hard API cap, not a CLI limit.
2. **`get_post_comments` silently filters `score < 3`** — `MIN_SCORE = 3` hardcoded in `get_post_comments.py`; no CLI flag to disable. API total vs. returned delta is large (e.g. 223-comment post → 39 returned).
3. **`search_subreddits` crashes on 2/7 queries** — `TypeError: unsupported format string passed to NoneType.__format__` in `format_subreddits()` line 52: `s.get('subscribers', 0)` returns `None` (not the default) when the Reddit API value is `null` (key present, value null). Crashing inputs: `q='claude'`, `q='context window'`.

All three are documented findings — fixes are outside this suite's scope and would be separate refactor work.
