# dev/api_limits/

## Purpose

Probe suite that measures actual payload sizes, item counts, latencies, and crash behavior for Reddit-CLI's 10 read-only tools against a curated input stack. Re-run when any tool's output format or API behavior changes, or when fan-out budgets for the planned `reddit-cli ask` meta-tool need refreshing. Findings directly inform Fan-out sizing and tool-exclusion decisions for that meta-tool — see `decisions/OldThemes/retrieval01_post_search/2026-05-26_pivot_to_meta_tool.md`.

## Modules

### 01_probe_payload.py (345 LOC)

**Purpose:** Sequential probe of 10 read-only reddit-cli tools across a curated input stack (7 queries × 5 subreddits × 3 users × 3 posts × 4 comment-filter variants ≈ 66 calls). Captures returned-count, output-size, latency, and crashes per call. Sleeps 1s between calls as rate-limit cushion.

**Reads:** Module-level constants (`QUERIES`, `SUBREDDITS`, `USERS`, `POSTS`, `COMMENT_FILTER_VARIANTS`); reddit-cli output via subprocess.
**Writes:** Timestamped report MD to `01_probe_payload_reports/<YYYY-MM-DD>_max_payload.md` (committed).
**Called by:** Manual invocation only.
**Calls out:** `re`, `statistics`, `subprocess`, `sys`, `time`, `datetime`, `pathlib` — all stdlib, no external dependencies.

### 02_probe_search_dedup.py (285 LOC)

**Purpose:** Quantifies unique-post yield when running `search_posts` across all 5 sort modes (`relevance`, `hot`, `top`, `new`, `comments`) at `--limit 100` per query. 7 queries × 5 modes = 35 calls. Computes per-query union, pairwise mode overlaps (10 pairs via C(5,2)), exclusive contribution per mode, and cross-query aggregates. Informs fan-out sizing for the `reddit-cli ask` meta-tool.

**Reads:** Module-level constants (`QUERIES`, `SORT_MODES`, `LIMIT`); `search_posts` CLI output via subprocess.
**Writes:** Per-call raw output to `/tmp/api_limits_probe/02_<query-id>__<mode>.txt` (NOT committed); timestamped report MD to `02_probe_search_dedup_reports/<YYYY-MM-DD>_search_dedup.md` (IS committed).
**Called by:** Manual invocation only.
**Calls out:** `itertools`, `re`, `statistics`, `subprocess`, `sys`, `time`, `datetime`, `pathlib` — all stdlib, no external dependencies.

### 03_inspect_full_post_body.py (96 LOC)

**Purpose:** One-shot diagnostic — calls Reddit's `/search.json` directly (no `src/reddit/*` intermediary) and prints the full raw post body plus all API-level fields for the first post with ≥500-char selftext. Verifies that the Reddit API delivers full selftext and shows exactly how many chars the current `formatting.py` 300-char truncation hides.

**Reads:** Optional CLI arg (query string); Reddit `/search.json` response via `requests`.
**Writes:** stdout only — no report files, no `/tmp` output.
**Called by:** Manual invocation only. Accepts optional query arg: `python3 03_inspect_full_post_body.py [query]`. Default: `"context window claude code"`.
**Calls out:** `requests` (external; installed in project `.venv`).

## Usage

```bash
# Payload probe (10 tools, ~66 calls, ~3–4 min)
python3 dev/api_limits/01_probe_payload.py

# Search dedup probe (search_posts × 5 modes, 35 calls, ~100–120 s)
python3 dev/api_limits/02_probe_search_dedup.py

# Full-body inspection diagnostic (1–2 calls, stdout only, ~2 s)
python3 dev/api_limits/03_inspect_full_post_body.py [optional-query]
```

Both scripts use `sys.executable` / venv-discovery to call `cli.py`. Rate-limit cushion: 1s sleep between every call.

## CLI Flags

None. Test inputs are module-level constants in each script — edit the constants block at the top to change the input stack.

## Expected Output

**01_probe_payload.py:**
- Console: per-tool progress line (`probe_search_posts ...`), then per-input result lines (`q='claude': 96 (1.91s)`)
- `01_probe_payload_reports/<YYYY-MM-DD>_max_payload.md`: summary table per tool, per-call detail, verified findings, fan-out implications

**02_probe_search_dedup.py:**
- Console: per-query progress with one line per sort mode (`relevance: 96 posts (2.3s)`)
- `02_probe_search_dedup_reports/<YYYY-MM-DD>_search_dedup.md`: summary table per query (counts + union + all-5 intersection), cross-mode overlap tables (10 mode-pairs per query), exclusive-contribution aggregates, fan-out implications

**03_inspect_full_post_body.py:**
- stdout only: POST SELECTION block, ALL TOP-LEVEL FIELDS block (108 fields), SELFTEXT FULL CONTENT block, SIZE BREAKDOWN, WHAT OUR src/reddit/* WOULD TRUNCATE TO block
- No report file. Pipe to `/tmp/` manually if you want to preserve output.

Report directories for 01/02 are committed; raw `/tmp/api_limits_probe/` output and 03 stdout are not. Re-running 01/02 on a new date appends a new timestamped report — historical comparison is part of the design.

## Known Findings (from 2026-05-26 run)

Three structural Reddit-API/CLI characteristics verified by this probe:

1. **`get_rising_posts` API-capped at 25** — all 5 calls with `--limit 100` returned ≤ 25 (max 25). Hard API cap, not a CLI limit.
2. **`get_post_comments` silently filters `score < 3`** — `MIN_SCORE = 3` hardcoded in `get_post_comments.py`; no CLI flag to disable. API total vs. returned delta is large (e.g. 223-comment post → 39 returned).
3. **`search_subreddits` crashes on 2/7 queries** — `TypeError: unsupported format string passed to NoneType.__format__` in `format_subreddits()` line 52: `s.get('subscribers', 0)` returns `None` (not the default) when the Reddit API value is `null` (key present, value null). Crashing inputs: `q='claude'`, `q='context window'`.

All three are documented findings — fixes are outside this suite's scope and would be separate refactor work.
