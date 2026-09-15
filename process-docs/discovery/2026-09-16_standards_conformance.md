# Comment/Docstring Removal + DOCS.md Reformat — Standards Conformance (2026-09-16)

## What This Covers

Milestone 2 of the module-standards-conformance pass: every comment except the three section markers (`# INFRASTRUCTURE`, `# ORCHESTRATOR`, `# FUNCTIONS`) and every docstring removed project-wide; every `DOCS.md` in a touched directory rewritten to the fixed Role/Public Interface/Flow/Modules/State format. This file covers the `discovery` area (`dev/discovery/*.py` and the discovery-relevant slice of `src/reddit/DOCS.md`, i.e. `search_subreddits.py`). Sibling entries in the `auth`, `delivery` and `retrieval` areas cover those areas.

## Triage Method

Per comment: if its substance was already stated in the owning `DOCS.md` (as it stood before this pass) or an existing `process-docs` entry, it was deleted with nothing relocated. If not, its substance was moved here verbatim before deletion. Zero code lines changed — this pass only removed comment/docstring text and rewrote markdown.

## Triage Result

| File | Hits | Deleted (covered) | Relocated |
|---|---|---|---|
| dev/discovery/01_probe_endpoint_compare.py | 13 | 13 | 0 |
| dev/discovery/02_probe_oberbegriff_top20.py | 6 | 6 | 0 |
| dev/discovery/03_probe_native_relevance_top20.py | 6 | 6 | 0 |
| dev/discovery/04_final_two_endpoint_dedup.py | 14 | 14 | 0 |
| dev/discovery/05_probe_content_search.py | 7 | 7 | 0 |
| dev/discovery/06_api_anomaly_probe.py | 17 | 17 | 0 |
| dev/discovery/07_pool_dump_for_eyeball.py | 11 | 11 | 0 |
| dev/discovery/08_layer4_top5_per_sub.py | 11 | 11 | 0 |
| dev/discovery/09_garbage_filter_probe.py | 1 | 1 | 0 |
| dev/discovery/garbage_filter_filters.py | 3 | 3 | 0 |
| dev/discovery/garbage_filter_parse.py | 6 | 5 | 1 |
| dev/discovery/garbage_filter_report.py | 6 | 6 | 0 |

Notes on the deleted-as-covered majority:
- The 7 `literal`/`broaden` inline comments in `04_final_two_endpoint_dedup.py` annotating `QUERIES_UMBRELLA_TERM` (e.g. `# literal — r/claude exists`, `# broaden — no r/btw community`) are word-for-word identical to the corrected `QUERIES_UMBRELLA_TERM` table in `process-docs/discovery/subreddit_discovery_2026-05-27.md`.
- The `# may be None` / `# may be None — kept as-is, never crashes` inline comments on the `subscribers` field (present in `01`, `02`, `03`, `04`) all note the same Reddit API quirk documented in `src/reddit/DOCS.md`'s (pre-rewrite) Gotchas bullet for `search_subreddits.py`, salvaged below.
- The `# Mirrors process-docs/discovery/picked_subs.md` and `# Mirrors process-docs/discovery/eyeball_test_suite.md` comments (in `07` and `08`) point at existing process-docs entries by name — by definition already covered by the entry they name.
- Every `git`-style section-label comment added during the milestone-1 split of `06_api_anomaly_probe.py` and `garbage_filter_report.py` (`# Section 1 — Summary table`, `# §2 Aggregate Results`, etc.) restates a literal markdown heading string on the very next code line — no information is lost by deleting them.
- The remaining function-header comments across all files restate what the module's `DOCS.md` Purpose bullet already says about that probe's fetch → parse → write pipeline.

## Relocated Comment

**`dev/discovery/garbage_filter_parse.py`, module-level constant `_DOT`/`META_RE`:**
```
# Meta-line parse patterns (middle dot U+00B7 used as field separator in MD output)
```
Substance: the regex `META_RE` that parses each post's meta line (`score=N · comments=N · upvote_ratio=N · age=Nd`) uses the Unicode middle-dot character U+00B7 (`·`) as the field separator, because that is the literal character `08_layer4_top5_per_sub.py`'s `write_tuple_report()` emits between fields — not a plain ASCII pipe or comma. This is a non-obvious formatting coupling between the probe-8 report writer and the probe-9 report parser, not stated in either module's `DOCS.md`.

## Salvage from DOCS.md (dev/discovery/)

`dev/discovery/DOCS.md` carried a `Gotchas` section. `Gotchas` is not one of the five allowed headings in the new fixed format (Role, Public Interface, Flow, Modules, State), so it was cut. Verbatim, before the cut:

- Probes 01-08 hit the public `www.reddit.com` JSON endpoints, which are now IP-blocked (403) — re-running them requires porting to `oauth.reddit.com` + Bearer headers first.
- `raw/` holds probe 07's raw post-pool dumps (data, not analysis); `md/` holds every other probe's analysis reports — kept apart per the report-vs-data split.

The first bullet (IP-block) is not repeated in the new `State` section; the second (raw/ vs md/ split) is preserved there since it describes state ownership, which the new format does cover.

## Salvage from src/reddit/DOCS.md

`src/reddit/DOCS.md` carried a `Gotchas` section covering three files; the whole section was cut for the same reason as above. The `search_subreddits.py` bullet is discovery-relevant and reproduced here verbatim; the other two bullets (`browser.py`, `fetch_posts.py`) are salvaged in the `auth` and `retrieval` area entries respectively.

- **search_subreddits.py** — `s.get('subscribers') or 0`: Reddit returns `null` for private/quarantine/u_-subs; `or 0` handles key-present-but-None case that `.get(key, default)` misses.

## Verification

Per-file LOC before → after (comment lines removed, all standalone except the one inline `# may be None` on the `subscribers` field in each of 01-04):
`01_probe_endpoint_compare.py` 311→299, `02_probe_oberbegriff_top20.py` 157→152, `03_probe_native_relevance_top20.py` 152→147, `04_final_two_endpoint_dedup.py` 156→150, `05_probe_content_search.py` 213→206, `06_api_anomaly_probe.py` 379→363, `07_pool_dump_for_eyeball.py` 264→254, `08_layer4_top5_per_sub.py` 239→229, `09_garbage_filter_probe.py` 28→27, `garbage_filter_parse.py` 167→161, `garbage_filter_filters.py` 67→64, `garbage_filter_report.py` 222→216.
`ast.parse` succeeds pre- and post-edit for every file. A line-by-line diff against the pre-edit copies shows only comment-text removals (whole-line deletions, or in the `subscribers` case, trailing-comment stripping that leaves the code token identical) — no code line was altered, reordered, or added.
