# Refactor sweep, orchestrator record and the Phase 4 control-flow scan (2026-09-16)

Orchestrator half of an `iterative-dev-refactor` run over this whole project. Phases 1 to 3 were
executed and merged. Phase 4 was scanned and deliberately NOT acted on — the list at the bottom is
the handover.

The per-milestone worker entries live in `process-docs/auth/`, `process-docs/discovery/`,
`process-docs/retrieval/` and `process-docs/delivery/`, all dated 2026-09-16. This entry holds what
only the orchestrator saw.

## Starting state, measured

29 Python modules, 5802 lines. Three modules over the 400-LOC ceiling and sixteen functions at or
above the 50-LOC ceiling, five of those at or above 100.

- `dev/retrieval/05_fetch_inspect.py` 491 LOC, its `write_report` alone 194
- `dev/discovery/09_garbage_filter_probe.py` 443 LOC, its `build_report` 162
- `dev/retrieval/06_single_call_topn_stability.py` 404 LOC, its `write_report` 156

All three oversized modules and fifteen of the sixteen oversized functions sat in `dev/`. Production
carried exactly one, `src/reddit/render_posts.py::render_comments_md` at 51 LOC.

After Phase 1: 35 modules, 6162 lines, zero modules over 400, zero functions at or above 50.

## Phase 2, the comment purge, in numbers

292 hits across 33 files: 291 comments and 1 docstring. 276 were deleted as already covered by the
owning `DOCS.md` or by an existing process-docs entry, 16 carried substance that existed nowhere
else and were relocated verbatim into the four area entries before deletion.

Five `DOCS.md` were rewritten to the Role / Public Interface / Flow / Modules / State format, and
all 33 module headings were cross-checked so the stated LOC equals the real `wc -l`.

## Phase 3

Every `DOCS.md` in this project was already under the 400-line split threshold, the largest at 105
lines, so no directory needed splitting into unit subfolders. `docs-drift-check` then reported
three symbol findings. Two were checker artifacts — the literal string `DOCS` inside a `DOCS.md`
filename reference, and the glob `*_workflow()` used as a naming convention rather than as a real
symbol — and both went into `.drift-whitelist.txt`. One was real drift: `dev/auth/DOCS.md` claimed
`headless_new.py` prints `RESULT: SUCCESS|FAILURE`, while the script actually prints `FAILED`.
Final drift state is zero across all three categories.

## What the sweep deliberately did NOT do

Five functions exist in this repository in two byte-identical copies. They were found during
Phase 1, reported rather than merged, and left exactly as they are, because unifying them is a
control-flow decision and not a size decision.

| Function | Both copies in | Status |
|---|---|---|
| `run_subprocess(cmd, cwd, tolerant=False)` | `dev/retrieval/03_index_and_search.py`, `dev/retrieval/04_index_5_per_sub.py` | byte-identical |
| `parse_index_stats(stdout)` | the same two files | byte-identical |
| `parse_search_results(output)` | the same two files | identical logic, whitespace-only difference |
| `count_github_urls(text)` | `dev/discovery/07_pool_dump_for_eyeball.py`, `dev/discovery/08_layer4_top5_per_sub.py` | byte-identical |
| `derive_media_marker(post)` | the same two files | byte-identical |

Separately, `build_markdown`, `fetch_sub_search`, `parse_posts` and `query_slug` appear in two
copies each that are similar but NOT identical — different limits, different return shapes,
different regex character classes. Those are not duplicates and must not be treated as such.

## Phase 4 candidate list, scanned and not classified

An AST pass over every `except` handler in the project, classified by what the handler does.
Fourteen handlers produce output, meaning they return a value, assign, or emit, rather than
re-raising. There are no handlers whose body is only `pass`, `continue` or `break`.

Ten of the fourteen are the same shape repeated across dev probe scripts: a network call wrapped in
`except Exception` that returns an empty list so the probe keeps going. Those are one decision, not
ten.

- `dev/discovery/01_probe_endpoint_compare.py:94` in `call_endpoint`
- `dev/discovery/02_probe_oberbegriff_top20.py:84` in `call_search`
- `dev/discovery/03_probe_native_relevance_top20.py:81` in `call_search`
- `dev/discovery/04_final_two_endpoint_dedup.py:87` in `fetch_endpoint`
- `dev/discovery/05_probe_content_search.py:98`, `06_api_anomaly_probe.py:143`,
  `07_pool_dump_for_eyeball.py:112`, `08_layer4_top5_per_sub.py:100` and
  `dev/retrieval/04_index_5_per_sub.py:101`, all in `fetch_sub_search`
- `dev/retrieval/05_fetch_inspect.py:240` in `expand_one_stub`

The four in production are the ones that actually need a user decision.

- `src/reddit/fetch_posts.py:47`, `fetch_sub_posts`, `except requests.exceptions.RequestException`
  logs a warning and returns `[]`. The caller cannot tell "this subreddit returned no posts" from
  "the request to this subreddit failed". This is the exact shape that was removed eight times in
  the websearch project's own Phase 4.
- `src/reddit/fetch_posts.py:75`, `fetch_post_comments_md`, same handler shape, returns `""`.
- `src/reddit/index_subreddits.py:50`, `index_subreddits_workflow`, `except RuntimeError` around
  `run_index()` returns a formatted run-details summary instead of the normal summary. This one is
  arguably a legitimate second artifact with a named cause, but it is a second output path and it
  belongs in the review.
- `src/reddit/index_subreddits.py:212`, `get_collection_stats`, `except Exception`.

That last one is worth naming for a different reason: a near-identical `get_collection_stats` that
shells out to `rag-cli list_collections` and regexes the chunk count out of stdout also exists three
times in the gh-cli project. Four copies of the same helper across two repositories, each with its
own swallow-and-return handler.

Three further handlers only log and continue, which is a tripwire shape, not a fallback:
`dev/auth/bg_launch.py:62` and `:110`, and `src/reddit/client.py:59`.

## Method notes for a successor

Main scanned, workers fixed. Every number above came from an AST walk run at orchestration level,
never from a worker's own count, and the worker was handed a concrete hit list rather than a rule.

The evidence standard that worked: pull the pre-refactor function with `git show`, feed old and new
the same fixtures covering every branch, diff the rendered output, require byte-identical. It caught
one real bug in this project — a count in `write_report` that was read from `step1_stats` rather
than from the sentinel list, which a reviewer reading the diff would very likely have missed.

For the comment purge, the strong check is not a behaviour test but AST equality: parse the file
before and after, strip docstrings from both trees, and compare the dumps. An identical tree means
the compiled bytecode cannot differ, for any input, not just the inputs a test happens to cover.
All 33 files in this project passed that check.

Most of this project's probe scripts cannot be re-run live — `www.reddit.com` is IP-blocked and the
OAuth path needs a headed session. Do not fake a live run to produce evidence. A fixture diff
against the pre-refactor code is the honest answer, and `py_compile` is never evidence of anything
except syntax.
