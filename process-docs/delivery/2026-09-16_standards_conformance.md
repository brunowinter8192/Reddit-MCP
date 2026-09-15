# Comment/Docstring Removal + DOCS.md Reformat — Standards Conformance (2026-09-16)

## What This Covers

Milestone 2 of the module-standards-conformance pass: every comment except the three section markers (`# INFRASTRUCTURE`, `# ORCHESTRATOR`, `# FUNCTIONS`) and every docstring removed project-wide; every `DOCS.md` in a touched directory rewritten to the fixed Role/Public Interface/Flow/Modules/State format. This file covers the `delivery` area (`cli.py` + root `DOCS.md`). Sibling entries in the `auth`, `discovery` and `retrieval` areas cover those areas — look there for their content, not here.

## Triage Method

Per comment: if its substance was already stated in the owning `DOCS.md` (as it stood before this pass) or an existing `process-docs` entry, it was deleted with nothing relocated. If not, its substance was moved here verbatim before deletion. Zero code lines changed — this pass only removed comment/docstring text and rewrote markdown.

## cli.py — Triage Result

| File | Hits | Deleted (covered) | Relocated |
|---|---|---|---|
| cli.py | 6 | 6 | 0 |

All 6 comments (2 import annotations, the `NoHelpParser` class comment, and 3 function-header comments on `main`/`build_parsers`/`dispatch`) restated what the pre-rewrite root `DOCS.md` Purpose/Public Interface/Flow/Gotchas bullets already said. Nothing relocated.

## Salvage from DOCS.md (root)

The root `DOCS.md` carried a `Gotchas` section. `Gotchas` is not one of the five allowed headings (Role, Public Interface, Flow, Modules, State) in the new fixed format, so it was cut. Verbatim, before the cut:

- Logging is configured in `cli.py` `main()` only — importing workflow modules outside the CLI produces no log sink.
- Help/usage output is deliberately disabled. The top-level parser is a `NoHelpParser(argparse.ArgumentParser)` subclass overriding `error()` and `print_help()`; both print a fixed sentence pointing at the `reddit-cli-search` skill and exit 2, never argparse's usage/flag listing. `add_subparsers()` propagates `parser_class=type(self)` automatically, so every subcommand (present and future) inherits the same behavior with no per-subcommand wiring. This is intentional — the CLI's normal `--help` was leaking undocumented flags (e.g. `--skip-index`) that let agents bypass the mandatory skill pipe.

The replacement `State` section in the rewritten `DOCS.md` names the log file and its owner but does not repeat the `NoHelpParser` rationale above — that rationale lives only here now.

## Verification

`cli.py`: 100 → 94 LOC (6 standalone comment lines removed, 0 inline). `ast.parse` succeeds pre- and post-edit. A line-by-line diff against the pre-edit copy shows only whole-line deletions of comment text — no code line was altered, reordered, or added. Import check: `python3 -c "import ast; ast.parse(open('cli.py').read())"` — OK.
