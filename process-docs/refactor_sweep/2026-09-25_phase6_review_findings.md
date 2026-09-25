# Phase 6 - four-eyes review findings (2026-09-25)

## Module structure
- Section order fixed in dev/auth/bg_launch.py, dev/auth/headless_new.py, dev/retrieval/A_reclean_corpus.py (ORCHESTRATOR now before FUNCTIONS; A_reclean_corpus keeps its argparse in a `parse_args` function, `--corpus` is now `type=Path`, default unchanged).
- Orchestrators now contain only calls (plus if-branches / result passing):
  - cli.py: `main` = configure_logging, build_parser, dispatch, print. `NoHelpParser` class moved from INFRASTRUCTURE into FUNCTIONS (after `build_parser`); `LOG_DIR` is an INFRASTRUCTURE constant. Unknown command now raises ValueError instead of returning None.
  - index_subreddits.py: new helpers check_query, log_start, prepare_doc_dir, elapsed_seconds, index_into_rag. Behaviour identical (empty query returns the same message).
  - search_subreddits.py: new helpers log_start, cap_limit, make_fetcher, no_subreddits_message, log_found. `format_subreddits` now takes the children list (its "No subreddits found." branch was unreachable and is gone). `MIN_LIMIT` and `EMPTY_QUERY` are module constants.
  - dev/discovery 01-09, dev/retrieval 01-04: every `main` reduced to calls (prepare_report_dir, start_run, build_report_path, print_done, ...). 03/04 lost their second ORCHESTRATOR function (`_t` -> `log_timing`, in FUNCTIONS) and gained `run_*_stage` wrappers; 04 collects stage seconds through `build_timings`.
- Stepdown order fixed in client.py, render_posts.py (build_markdown / render_comments_md first, format_date / format_score last because both entry points use them), index_subreddits.py.
- dev/retrieval 05, 06 and inspect_full_post_body were not in the confirmed list and were not touched.

## DOCS.md
- Flow cut to <= 5 lines in src/reddit, dev/discovery, dev/retrieval. Counts removed from the three files. Salvage of the removed numbers (a successor may need them for the process-docs of the areas): probe 01 = 48 calls / 7 test queries + term-splits / 1s sleep; probe 02 = 7 calls, top-20; probe 04 = 14 calls; probe 05 = 25 calls; probe 06 = 29 calls (4 cases x 7 variants + 1 control), 3 transient + 1 sparse; probe 07 = 25 calls, 7 raw dumps; probe 08 = 40 calls, 9/10 HIT, 10 report MDs; garbage filter = 200 posts, 8 filters (F1A-F3D + F4A), report says 48% garbage recall / 68% useful recall; retrieval 01 = 10 tools, ~66 calls; 02 = 35 calls, limit=100; 05 = 35 posts; 06 = 442-comment post, margin 14 points; src/reddit: index limit 5, deep limit 50, 1 call/sub with 1s sleep, comments sort=top limit=1000 with 1s sleep between posts.
- LOC in all module headings regenerated from `wc -l`; docs-drift-check reports 0 findings.

## Verification
- py_compile of cli.py, src, dev; an AST scan for undefined names (only closure false positives); an automatic check that every module has sections in order and exactly one ORCHESTRATOR function.
- dev/discovery/09_garbage_filter_probe.py re-run (hermetic, reads local MDs): `md/09_2026-05-27_initial.md` byte-identical (git shows no change). Its stdout prints garbage_recall=43% while the report says 48% - pre-existing (the print formula was moved unchanged); not investigated.
- A_reclean_corpus.py dry-run on an empty temp dir works; other dev probes need live Reddit and were checked by compile + diff review only.
- Live: `cli.py search_subreddits "espresso machine"` OK. `deep "descaling frequency" espresso --skip-index --sort-by hot` OK with the output dir redirected to /tmp/scratch_p6 (the CLI has no output-dir option, so the run goes through `python -c` that sets `src.reddit.index_subreddits.RAG_DOC_DIR` and calls `cli.main()`); 13 MDs written to scratch, then removed. `cli.py bogus` still prints the help text.

## Open from Phase 5
The 12 espresso__*.md files from the Phase 5 live run may still sit in rag-cli/data/documents/reddit-cli-posts (never indexed; see the Phase 5 entry in this area). The count was checked at the end of this phase.
