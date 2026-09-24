# dev/retrieval/

## Role
Merged probe suite for the retrieval pipeline: payload/latency characterisation of the old read tools, `search_posts` cross-mode dedup yield, end-to-end fetch→MD→index→search timing, comment-tree call-pattern/stability probes, and the corpus reclean utility. Backs `process-docs/retrieval/`. Re-run when tool output formats, API behavior, or the comment-fetch/indexing pipeline change.

## Public Interface
No `__init__.py` — not a package. Each numbered script (plus `A_reclean_corpus.py` and `inspect_full_post_body.py`) is a standalone dev entry point, run directly (`python dev/retrieval/<name>.py`).

## Flow
Most scripts are self-contained: fetch via `requests`/subprocess → build result dicts → write a report MD. Two probes split entry from report: `05_fetch_inspect.py` → `fetch_inspect_tree.py` (comment-tree analysis) + `fetch_inspect_report.py` (report build); `06_single_call_topn_stability.py` → `single_call_stability_report.py` (report build). `A_reclean_corpus.py` loads `src/reddit/text_cleaning.py` by path instead of fetching anything.

## Modules

### 01_payload_limits.py (347 LOC)

**Purpose:** Sequential probe of 10 since-removed read-only tools over a curated input stack (~66 calls): returned-count, output-size, latency, crashes.
**Reads:** module-level probe input constants; reddit-cli output via subprocess.
**Writes:** report MD to `md/01_<date>_max_payload.md`.
**Called by:** run manually (dev entry point).
**Calls out:** stdlib only (`subprocess`, `statistics`, ...).

---

### 02_search_dedup.py (301 LOC)

**Purpose:** Unique-post yield of `search_posts` across all 5 sort modes at limit=100 (35 calls): per-query union, pairwise mode overlaps, exclusive contribution per mode.
**Reads:** module-level constants; `search_posts` CLI output via subprocess.
**Writes:** per-call raw output to `/tmp/api_limits_probe/` (not committed); report MD to `md/02_<date>_search_dedup.md`.
**Called by:** run manually (dev entry point).
**Calls out:** stdlib only.

---

### inspect_full_post_body.py (90 LOC)

**Purpose:** One-shot diagnostic printing the full raw body and API fields of the first long-selftext post; verifies full selftext delivery. Truncation-comparison block is stale.
**Reads:** optional CLI query arg; Reddit `/search.json` via `requests`.
**Writes:** stdout only.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 03_index_and_search.py (369 LOC)

**Purpose:** Five-stage end-to-end probe for one query across 5 sort modes: fetch, strip, per-post MD, index into a temp RAG collection, search, report with per-stage timing.
**Reads:** module-level probe constants; Reddit API via `requests`; RAG toolchain stdout.
**Writes:** per-post MDs to `/tmp` + ephemeral RAG doc dir (not committed); report MD to `md/03_<date>_<query-slug>.md`.
**Called by:** run manually (dev entry point; project `.venv` Python).
**Calls out:** `requests`; `workflow.py index-dir` + `rag-cli` via subprocess (RAG project).

---

### 04_index_5_per_sub.py (357 LOC)

**Purpose:** Five-stage end-to-end probe for one L4 query across 4 claude subs, 5 posts each: fetch, dedup, MD, index, search smoke plus gold-post check.
**Reads:** module-level probe constants; Reddit API via `requests`; RAG toolchain stdout.
**Writes:** per-post MDs to `/tmp` + `reddit_posts` RAG doc dir (not committed); report MD to `md/04_<date>_<query-slug>.md`.
**Called by:** run manually (dev entry point; project `.venv` Python).
**Calls out:** `requests`; `workflow.py index-dir` + `rag-cli` via subprocess (RAG project).

---

### 05_fetch_inspect.py (77 LOC)

**Purpose:** Entry point for the comment-tree probe over 35 claude-sub posts — discovers test posts, fetches comment trees, delegates analysis and reporting.
**Reads:** module-level constants; `/r/{sub}/comments/{post_id}.json` via `requests`.
**Writes:** nothing directly — delegates to `fetch_inspect_report.py`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`; `fetch_inspect_tree.py`, `fetch_inspect_report.py`.

---

### fetch_inspect_tree.py (230 LOC)

**Purpose:** Comment-tree walk/stats (t1/more-stub counting per depth) and `/api/morechildren` stub expansion for one post.
**Reads:** nothing (operates on passed-in raw API data); `/api/morechildren` via `requests` (stub expansion only).
**Writes:** nothing (returns dicts).
**Called by:** `05_fetch_inspect.py`.
**Calls out:** `requests`.

---

### fetch_inspect_report.py (241 LOC)

**Purpose:** Builds the full markdown report (run config, per-post stats, aggregate stats, morechildren result, structural example, findings) for the comment-tree probe.
**Reads:** nothing (operates on passed-in stats/result dicts).
**Writes:** report MD to `md/05_<date>_claude_subs.md`.
**Called by:** `05_fetch_inspect.py`.
**Calls out:** stdlib only.

---

### 06_single_call_topn_stability.py (233 LOC)

**Purpose:** Top-N stability probe on one 442-comment post: single call versus full expansion. Result: true top-10 is fully in the initial call (margin 14 points).
**Reads:** module-level constants; OAuth `/r/{sub}/comments/{post_id}` via `requests`; browser-session token mint.
**Writes:** nothing directly — delegates to `single_call_stability_report.py`.
**Called by:** run manually (dev entry point; sets `REDDIT_HEADED=1` internally).
**Calls out:** `requests`; probe-local browser mint logic; `single_call_stability_report.py`.

---

### single_call_stability_report.py (191 LOC)

**Purpose:** Builds the full markdown report (single-call result, expansion, top-10 stability, safety margin, conclusion) for the top-N stability probe.
**Reads:** nothing (operates on passed-in stats/result dicts).
**Writes:** report MD to `md/06_2026-05-29_1q3t579.md`.
**Called by:** `06_single_call_topn_stability.py`.
**Calls out:** stdlib only.

---

### A_reclean_corpus.py (169 LOC)

**Purpose:** Reclean existing corpus MDs by stripping reddit UI chrome links in place. Dry-run default; `--apply` overwrites after a backup.
**Reads:** corpus MDs at the default corpus path; `src/reddit/text_cleaning.py` via importlib path-load (single regex source).
**Writes:** overwrites changed corpus MDs (`--apply`); dry-run prints a change report.
**Called by:** run manually (dev entry point).
**Calls out:** stdlib only.

---

## State
- `md/` — one report MD per probe run, named `<NN>_<date>_*.md`; overwritten on re-run.
- Default corpus path (in `A_reclean_corpus.py`) — points at the live `reddit-cli-posts` RAG corpus; `--apply` mutates it in place after a backup copy.
