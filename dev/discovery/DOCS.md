# dev/discovery/

## Role
Probe suite for subreddit discovery and intra-sub content search: endpoint comparison, ranking strategy, content-search pipeline validation, L4 gold-post validation, and the (negative-result) structural garbage filter. Backs `process-docs/discovery/`.

## Public Interface
No `__init__.py` — not a package. Each numbered script is a standalone dev entry point, run directly (`python dev/discovery/<NN>_name.py`).

## Flow
Probes 01-08 are independent one-shot scripts: fetch via `requests` → build result dicts → write a report MD. `09_garbage_filter_probe.py` is the one multi-module flow: entry → `garbage_filter_parse.py` (parse the probe-8 MDs) → `garbage_filter_filters.py` (apply the filter pipeline) → `garbage_filter_report.py` (build and return the report string) → entry writes it to disk.

## Modules

### 01_probe_endpoint_compare.py (299 LOC)

**Purpose:** Compare three subreddit-discovery endpoints (`/subreddits/search`, `/api/search_reddit_names`, `/api/subreddit_autocomplete_v2`) across 7 test queries + term-splits (48 calls, 1s sleep). Bypasses `src/reddit/` formatters.
**Reads:** Reddit public JSON endpoints via `requests`; module-level query constants.
**Writes:** report MD to `md/01_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 02_probe_oberbegriff_top20.py (152 LOC)

**Purpose:** Umbrella-term discovery probe on `/subreddits/search` with subscriber re-sort, top-20 per query (7 calls). Result: subscriber sort buries topic subs under mega-subs — rejected.
**Reads:** `/subreddits/search` via `requests`.
**Writes:** report MD to `md/02_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 03_probe_native_relevance_top20.py (147 LOC)

**Purpose:** Same as probe 02 but WITHOUT re-sort — first 20 in Reddit-native relevance order. Result: native order wins (adopted).
**Reads:** `/subreddits/search` via `requests`.
**Writes:** report MD to `md/03_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 04_final_two_endpoint_dedup.py (150 LOC)

**Purpose:** Reference implementation of the converged two-endpoint discovery architecture: `/subreddits/search` (native order) + `/api/subreddit_autocomplete_v2` (name safety net), dedup by `display_name.lower()`, top-10 with source tag. Model for a future `search_subreddits` migration (not migrated).
**Reads:** both endpoints via `requests` (14 calls).
**Writes:** report MD to `md/04_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 05_probe_content_search.py (206 LOC)

**Purpose:** Content-search pipeline validation inside the manually-picked subs (`process-docs/discovery/picked_subs.md`, hardcoded): `/r/<sub>/search.json` with `restrict_sr=true`, dedup by post id, per-query yield + top-10 by score (25 calls).
**Reads:** `/r/<sub>/search.json` via `requests`.
**Writes:** report MD to `md/05_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 06_api_anomaly_probe.py (363 LOC)

**Purpose:** Variant-matrix probe isolating the probe-5 0-result anomalies: 4 anomaly cases × 7 param/UA variants + 1 control (29 calls). Result: 3 cases transient (index catch-up), 1 case a genuinely sparse sub corpus — no API bug.
**Reads:** `/r/<sub>/search.json` via `requests`.
**Writes:** report MD to `md/06_<date>_initial.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 07_pool_dump_for_eyeball.py (254 LOC)

**Purpose:** Full post-pool dump per query for human eyeball selection: every text post (non-empty selftext) sorted by score, full selftext, `[gh: N]` GitHub-URL and `[media: ...]` attachment markers (25 calls).
**Reads:** `/r/<sub>/search.json` via `requests`; picked subs hardcoded.
**Writes:** 7 raw corpus dumps to `raw/07_<query_slug>_<date>.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 08_layer4_top5_per_sub.py (229 LOC)

**Purpose:** L4 validation against `process-docs/discovery/eyeball_test_suite.md`: per tuple, Reddit relevance top-5 in each of the 4 claude subs, gold post marked ⭐ (40 calls). Result: 9/10 HIT, 8 at rank 1.
**Reads:** `/r/<sub>/search.json` via `requests`.
**Writes:** 10 report MDs to `md/08_tupel_<N>_<slug>_<date>.md`.
**Called by:** run manually (dev entry point).
**Calls out:** `requests`.

---

### 09_garbage_filter_probe.py (27 LOC)

**Purpose:** Entry point for the structural garbage-filter pipeline over the 200 probe-8 posts: parse, filter, report, print `[DONE]` summary.
**Reads:** nothing directly — delegates to `garbage_filter_parse.py`.
**Writes:** nothing directly — delegates to `garbage_filter_report.py`.
**Called by:** run manually (dev entry point).
**Calls out:** `garbage_filter_parse.py`, `garbage_filter_filters.py`, `garbage_filter_report.py`.

---

### garbage_filter_parse.py (161 LOC)

**Purpose:** Parses the 10 probe-8 tupel MDs into 200 per-post dicts, attaching ground-truth labels from `process-docs/discovery/eyeball_classification_report.md`.
**Reads:** `md/08_tupel_*.md` reports.
**Writes:** nothing (returns dicts).
**Called by:** `09_garbage_filter_probe.py`.
**Calls out:** stdlib only.

---

### garbage_filter_filters.py (64 LOC)

**Purpose:** Applies the 8-filter pipeline (F1A–F3D per-post, F4A per-tupel crosspost dedup) to the parsed post dicts, first-fires labeling.
**Reads:** nothing (operates on passed-in post dicts).
**Writes:** nothing (mutates `post['filter']` in place, returns list).
**Called by:** `09_garbage_filter_probe.py`.
**Calls out:** stdlib only.

---

### garbage_filter_report.py (216 LOC)

**Purpose:** Builds the full markdown report (pipeline spec, aggregate results, per-tupel results, false positives/negatives) from the filtered posts. Negative result documented: 48% garbage recall at 68% useful recall — algorithmic content filtering rejected.
**Reads:** nothing (operates on passed-in post dicts).
**Writes:** nothing (returns report string; caller writes to `md/09_2026-05-27_initial.md`).
**Called by:** `09_garbage_filter_probe.py`.
**Calls out:** stdlib only.

---

## State
- `md/` — one report MD per probe run, named `<NN>_<date>_*.md`; overwritten on re-run, read by nothing downstream except human review and (for probe 09) `garbage_filter_parse.py` reading probe 08's MDs.
- `raw/` — probe 07's raw post-pool dumps; data, not analysis, kept apart from `md/`.
