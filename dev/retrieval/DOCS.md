# dev/retrieval/

## Purpose

Merged probe suite for the planned `reddit-cli ask` meta-tool's retrieval pipeline, combining three original investigation phases into one numbered sequence:

- **Phase api_limits** (scripts 01-02, `inspect_full_post_body.py`): payload-size/latency/crash characterisation of the 10 read-only reddit-cli tools, and `search_posts` cross-mode dedup yield. Findings inform fan-out sizing and tool-exclusion decisions for the meta-tool.
- **Phase meta_tool_probe** (scripts 03-04): end-to-end pipeline probes (fetch → write MD → index into RAG → search → report) at different fetch volumes, measuring per-stage wall-clock timing to find bottlenecks.
- **Phase comments_probe** (scripts 05-06): empirical questions about the Reddit comments API — call pattern, comment volume, structural representation, top-N stability under `more`-stub hiding.

Re-run when any tool's output format or API behavior changes, when fan-out budgets need refreshing, or when the comment-fetch/indexing pipeline changes. See `decisions/retrieval.md`.

## Modules

### 01_payload_limits.py (345 LOC)

*Phase: api_limits.*

**Purpose:** Sequential probe of 10 read-only reddit-cli tools across a curated input stack (7 queries × 5 subreddits × 3 users × 3 posts × 4 comment-filter variants ≈ 66 calls). Captures returned-count, output-size, latency, and crashes per call. Sleeps 1s between calls as rate-limit cushion.

**Reads:** Module-level constants (`QUERIES`, `SUBREDDITS`, `USERS`, `POSTS`, `COMMENT_FILTER_VARIANTS`); reddit-cli output via subprocess.
**Writes:** Timestamped report MD to `01_payload_limits_reports/<YYYY-MM-DD>_max_payload.md` (committed).
**Called by:** Manual invocation only.
**Calls out:** `re`, `statistics`, `subprocess`, `sys`, `time`, `datetime`, `pathlib` — all stdlib, no external dependencies.

### 02_search_dedup.py (285 LOC)

*Phase: api_limits.*

**Purpose:** Quantifies unique-post yield when running `search_posts` across all 5 sort modes (`relevance`, `hot`, `top`, `new`, `comments`) at `--limit 100` per query. 7 queries × 5 modes = 35 calls. Computes per-query union, pairwise mode overlaps (10 pairs via C(5,2)), exclusive contribution per mode, and cross-query aggregates. Informs fan-out sizing for the `reddit-cli ask` meta-tool.

**Reads:** Module-level constants (`QUERIES`, `SORT_MODES`, `LIMIT`); `search_posts` CLI output via subprocess.
**Writes:** Per-call raw output to `/tmp/api_limits_probe/02_<query-id>__<mode>.txt` (NOT committed); timestamped report MD to `02_search_dedup_reports/<YYYY-MM-DD>_search_dedup.md` (IS committed).
**Called by:** Manual invocation only.
**Calls out:** `itertools`, `re`, `statistics`, `subprocess`, `sys`, `time`, `datetime`, `pathlib` — all stdlib, no external dependencies.

### inspect_full_post_body.py (96 LOC)

*Phase: api_limits.*

**Purpose:** One-shot diagnostic — calls Reddit's `/search.json` directly (no `src/reddit/*` intermediary) and prints the full raw post body plus all API-level fields for the first post with ≥500-char selftext. Verifies that the Reddit API delivers full selftext and shows exactly how many chars the current `formatting.py` 300-char truncation hides.

**Reads:** Optional CLI arg (query string); Reddit `/search.json` response via `requests`.
**Writes:** stdout only — no report files, no `/tmp` output.
**Called by:** Manual invocation only. Accepts optional query arg: `python3 inspect_full_post_body.py [query]`. Default: `"context window claude code"`.
**Calls out:** `requests` (external; installed in project `.venv`).

### 03_index_and_search.py (362 LOC)

*Phase: meta_tool_probe.*

**Purpose:** Five-stage end-to-end probe for one query across all 5 `search_posts` sort modes. Fetches posts directly from Reddit's `/search.json`, strips to 10 fields, writes per-post Markdown, indexes into a temporary RAG collection via `workflow.py index-dir --force`, runs `rag-cli search_hybrid`, and writes a structured report. `LIMIT` constant controls posts per sort mode (set low for timing characterisation, high for recall evaluation). Emits `[TIMING]` lines to stdout before/after each stage.

**Reads:** `QUERY`, `SORT_MODES`, `LIMIT` module-level constants; Reddit `/search.json` API via `requests`; `workflow.py` stdout for chunk count; `rag-cli search_hybrid` stdout for search results.
**Writes:** Per-post MDs to `/tmp/reddit_meta_probe_<unix_ts>/` (NOT committed); same MDs copied to `$RAG_ROOT/data/documents/reddit_meta_probe/` (NOT committed, ephemeral); report MD to `03_index_and_search_reports/<YYYY-MM-DD>_<query-slug>.md` (IS committed).
**Called by:** Manual invocation only. Must be run with the Reddit project's `.venv` Python (has `requests`).
**Calls out:** `requests` (external, Reddit project `.venv`); `workflow.py index-dir` via subprocess (RAG project); `rag-cli` via subprocess (RAG project).

### 04_index_5_per_sub.py (354 LOC)

*Phase: meta_tool_probe.*

**Purpose:** Five-stage end-to-end probe for one L4-query across 4 hardcoded subreddits (`ClaudeAI`, `ClaudeCode`, `Anthropic`, `claude`), limit=5 per sub. Measures per-stage wall-clock timing for the production-direction pipeline: per-sub fetch (`/r/<sub>/search.json sort=relevance`) → F4A title-hash crosspost dedup (keep highest-score on collision) → per-post Markdown → index into persistent `reddit_posts` RAG collection → `rag-cli search_hybrid` smoke → report. Hardcoded to Tupel 1 of `dev/discovery/eyeball_test_suite.md` (query: `claude code workflow tips`, gold post `1oivjvm`).

**Reads:** `QUERY`, `SUBS`, `LIMIT`, `COLLECTION`, `GOLD_POST_ID` module-level constants; Reddit `/r/<sub>/search.json` API via `requests`; `workflow.py` stdout for chunk count; `rag-cli search_hybrid` stdout for search results.
**Writes:** Per-post MDs to `/tmp/reddit_posts_probe_<unix_ts>/` (NOT committed); same MDs copied to `$RAG_ROOT/data/documents/reddit_posts/` (NOT committed, collection is persistent and re-purged each run); report MD to `04_index_5_per_sub_reports/<YYYY-MM-DD>_<query-slug>.md` (IS committed).
**Called by:** Manual invocation only. Must be run with the Reddit project's `.venv` Python (has `requests`).
**Calls out:** `requests` (external, Reddit project `.venv`); `workflow.py index-dir` via subprocess (RAG project); `rag-cli` via subprocess (RAG project).

### 05_fetch_inspect.py (491 LOC)

*Phase: comments_probe.*

**Purpose:** Empirical probe: fetches comment trees for 35 claude-sub posts, walks trees for t1/more stats, expands one more-stub via `/api/morechildren`, dumps structural field example, writes report MD. Answers call-pattern, comment-volume, and structural-representation questions for the comment-indexing design — see `decisions/retrieval.md`.

**Reads:** Module-level constants; Reddit `/r/{sub}/comments/{post_id}.json` API via `requests`.
**Writes:** Timestamped report MD to `05_fetch_inspect_reports/<YYYY-MM-DD>_claude_subs.md` (committed).
**Called by:** Manual invocation only.
**Calls out:** `requests` (external).

### 06_single_call_topn_stability.py (404 LOC)

*Phase: comments_probe.*

**Purpose:** Top-N stability probe on a single high-comment-count post (`r/ClaudeAI/1q3t579`, 442 comments). Measures whether one API call captures the genuine top-10-by-score comments, or whether `more`-stubs can hide a high-score comment. Three steps: (1) single call with `sort=top, limit=1000`, (2) recursive morechildren expansion of all stubs until 0 remain, (3) sort complete set by score → true top 10 with initial/loaded labels + global safety margin of highest-scored loaded comment vs rank-10 cutoff. Uses OAuth Bearer auth (headed Chrome required — see `decisions/OldThemes/auth/oauth_read_migration.md`).

**Reads:** Module-level constants; Reddit OAuth `/r/{sub}/comments/{post_id}` API via `requests`; mints a Bearer token via headed-Chrome session.
**Writes:** Report MD to `06_single_call_topn_stability_reports/2026-05-29_1q3t579.md` (committed).
**Called by:** Manual invocation only. Requires headed Chrome (`REDDIT_HEADED=1` set inside script).
**Calls out:** `requests` (external); browser-session mint path (`src/reddit/browser.py` equivalent probe-local logic).

### A_reclean_corpus.py (194 LOC)

*Utility, no phase origin — post-dates all three probe phases.*

**Purpose:** Reclean existing corpus MDs — strips reddit UI chrome links in place. Loads `strip_reddit_chrome_links` from `src/reddit/text_cleaning.py` (single source of truth, no regex duplication) via importlib path-load to satisfy dev/ isolation convention.

**Reads:** Corpus MD files at `DEFAULT_CORPUS` (override via `--corpus`); `src/reddit/text_cleaning.py` via importlib path-load.
**Writes:** Overwrites changed corpus MDs in place when `--apply` passed (backs up corpus dir first); dry-run (default) reports changes without writing.
**Called by:** Manual invocation only.
**Calls out:** none external — stdlib only (`argparse`, `importlib.util`, `re`, `shutil`, `pathlib`).

## Usage

```bash
# Payload probe (10 tools, ~66 calls, ~3-4 min)
python3 dev/retrieval/01_payload_limits.py

# Search dedup probe (search_posts x 5 modes, 35 calls, ~100-120 s)
python3 dev/retrieval/02_search_dedup.py

# Full-body inspection diagnostic (1-2 calls, stdout only, ~2 s)
python3 dev/retrieval/inspect_full_post_body.py [optional-query]

# End-to-end index-and-search probe (single query, all 5 sort modes)
/path/to/.venv/bin/python dev/retrieval/03_index_and_search.py

# End-to-end 4-sub probe (limit=5 per sub, hardcoded Tupel 1)
/path/to/.venv/bin/python dev/retrieval/04_index_5_per_sub.py

# Comment-tree fetch/inspect probe (35 posts)
/path/to/.venv/bin/python3 dev/retrieval/05_fetch_inspect.py > /tmp/comments_probe_run.md 2>&1

# Single-call top-N stability probe (requires headed Chrome)
.venv/bin/python3 dev/retrieval/06_single_call_topn_stability.py > /tmp/06_probe.txt 2>&1

# Corpus reclean utility (dry-run default)
.venv/bin/python dev/retrieval/A_reclean_corpus.py
.venv/bin/python dev/retrieval/A_reclean_corpus.py --apply
```

Scripts 01/02/03/04 use `sys.executable` / venv-discovery to call `cli.py` or the RAG toolchain. Rate-limit cushion: 1s sleep between calls throughout.

## CLI Flags

None for 01-06 — all parameters are module-level constants (edit the constants block at the top to change the input stack).

`A_reclean_corpus.py`:

| Flag | Effect |
|---|---|
| `--apply` | Write changes to disk (backs up corpus dir first) |
| `--corpus DIR` | Override default corpus path |

## Expected Output

**01_payload_limits.py:** Console per-tool progress; `01_payload_limits_reports/<YYYY-MM-DD>_max_payload.md` with summary table per tool, per-call detail, verified findings, fan-out implications.

**02_search_dedup.py:** Console per-query progress; `02_search_dedup_reports/<YYYY-MM-DD>_search_dedup.md` with summary table per query, cross-mode overlap tables, exclusive-contribution aggregates, fan-out implications.

**inspect_full_post_body.py:** stdout only — POST SELECTION, ALL TOP-LEVEL FIELDS (108 fields), SELFTEXT FULL CONTENT, SIZE BREAKDOWN, truncation-comparison block. No report file.

**03_index_and_search.py:** Console `[TIMING]` lines per stage; `03_index_and_search_reports/<YYYY-MM-DD>_<query-slug>.md` with run config, fetch stats, indexing stats, RAG search top-12, distinct post coverage, observations.

**04_index_5_per_sub.py:** Console `[TIMING]` lines per stage; `04_index_5_per_sub_reports/<YYYY-MM-DD>_<query-slug>.md` with stage-timings table, fetch/dedup stats, indexing stats, gold-post check, RAG search top-12, observations.

**05_fetch_inspect.py:** `05_fetch_inspect_reports/<YYYY-MM-DD>_claude_subs.md` — t1/more coverage stats across 35 posts, depth distribution, structural field example, expansion-call result.

**06_single_call_topn_stability.py:** `06_single_call_topn_stability_reports/2026-05-29_1q3t579.md` — true top-10 by score with initial/loaded labels, safety margin of highest-scored loaded comment vs rank-10 cutoff.

**A_reclean_corpus.py:** Console-only change report (dry-run) or in-place overwrite + backup confirmation (`--apply`).

Report directories for 01/02/03/04/05/06 are committed; raw `/tmp/` output is not.

## Known Findings

### Payload probe (2026-05-26 run)

Three structural Reddit-API/CLI characteristics verified:

1. **`get_rising_posts` API-capped at 25** — all 5 calls with `--limit 100` returned ≤ 25. Hard API cap, not a CLI limit.
2. **`get_post_comments` silently filters `score < 3`** — `MIN_SCORE = 3` hardcoded; no CLI flag to disable. API total vs. returned delta is large (e.g. 223-comment post → 39 returned).
3. **`search_subreddits` crashes on 2/7 queries** — `TypeError: unsupported format string passed to NoneType.__format__` in `format_subreddits()`: `s.get('subscribers', 0)` returns `None` (not the default) when the Reddit API value is `null`. Crashing inputs: `q='claude'`, `q='context window'`.

All three are documented findings — fixes are outside this suite's scope.

### End-to-end indexing (01-probe, LIMIT=5, query: `context window claude code`)

Indexing is the bottleneck: 128.3s for 20 posts / 119 chunks (avg 6.0 chunks/post, ~1.08s/chunk embedding latency on Qwen3-8B). Scales linearly — 400 posts ≈ 2400 chunks ≈ ~43 min. Rules out synchronous per-request indexing at limit=100; pre-indexing or batch-async required. `relevance` mode returned 0 posts at LIMIT=5 for this query — API-side, not a script bug.

### End-to-end indexing (02-probe, 4 subs x limit=5, query: `claude code workflow tips`)

20 fetched (5/sub) → 17 after F4A title-hash dedup (3 crossposts dropped). Indexing 76.6s for 17 posts / 69 chunks (~1.11s/chunk), consistent with 01-probe baseline. Gold post `1oivjvm` fetched, indexed (27 chunks, highest in batch), appears at search ranks 2/3/7, score range 0.9981-0.9999.

### Comments probe

29/35 posts reach ≥95% coverage with a single `limit=500, depth=10` call; 6/35 posts contain more-stubs (17.1%), min coverage 50%, median 97.7%. 71.6% of all 3329 comments sit at depth 0-1 (strongly shallow distribution). Single-call top-10-by-score is stable: all 10 true top-10 comments present in the initial call for `r/ClaudeAI/1q3t579`; highest-scored stub-hidden comment ranks #31 (score 3 vs rank-10 cutoff 17, safety margin 14). Full detail: `06_single_call_topn_stability_reports/2026-05-29_1q3t579.md`.
