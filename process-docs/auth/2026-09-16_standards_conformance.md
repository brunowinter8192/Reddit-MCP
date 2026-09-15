# Comment/Docstring Removal + DOCS.md Reformat — Standards Conformance (2026-09-16)

## What This Covers

Milestone 2 of the module-standards-conformance pass: every comment except the three section markers (`# INFRASTRUCTURE`, `# ORCHESTRATOR`, `# FUNCTIONS`) and every docstring removed project-wide; every `DOCS.md` in a touched directory rewritten to the fixed Role/Public Interface/Flow/Modules/State format. This file covers the `auth` area (`dev/auth/*.py` and the auth-relevant slice of `src/reddit/DOCS.md`, i.e. `browser.py`). Sibling entries in the `delivery`, `discovery` and `retrieval` areas cover those areas.

## Triage Method

Per comment: if its substance was already stated in the owning `DOCS.md` (as it stood before this pass) or an existing `process-docs` entry, it was deleted with nothing relocated. If not, its substance was moved here verbatim before deletion. Zero code lines changed — this pass only removed comment/docstring text and rewrote markdown.

## Triage Result

| File | Hits | Deleted (covered) | Relocated |
|---|---|---|---|
| dev/auth/bg_launch.py | 7 | 6 | 1 |
| dev/auth/headless_new.py | 6 | 6 | 0 |

`bg_launch.py`'s other 6 comments (kill_stale_chrome, launch_chrome_background, wait_for_cdp, get_token_v2, and the `browser.connect()`/`tabs[0]` two-line rationale) were deleted as already covered — the `browser.connect() does tabs[0]` failure and its `_setup_ws_address()` + `new_tab()` fix are documented in full, with more detail than the comment, in `process-docs/auth/background_chrome_launch.md`. `headless_new.py`'s 6 comments (stealth UA rationale, kill_stale_chrome, build_headless_options, the `--headless=new` vs `options.headless=True` distinction, get_token_v2) are all covered by `process-docs/auth/background_chrome_launch.md` and `process-docs/auth/2026-05-29_headless_detection_token_blocker.md`, or — for the `--headless=new` vs `options.headless=True` distinction specifically — by `src/reddit/DOCS.md`'s (pre-rewrite) Gotchas bullet for `browser.py`, salvaged below.

## Relocated Comment

**`dev/auth/bg_launch.py`, function `build_options()`:**
```
# Build minimal ChromiumOptions (no headless, no binary launch — connect-only)
```
Substance: in the Wiring-B probe, `build_options()` deliberately returns a near-empty `ChromiumOptions` (just `headless = False`) because Chrome is pre-launched externally via `open -gj`; pydoll only attaches to it via CDP (`_setup_ws_address()` + `new_tab()`) and never launches its own Chrome binary in this script, so none of the launch-time flags used elsewhere (`--headless=new`, stealth UA, anti-detection args) apply here.

## Salvage from src/reddit/DOCS.md

`src/reddit/DOCS.md` carried a `Gotchas` section covering three files. `Gotchas` is not one of the five allowed headings in the new fixed format (Role, Public Interface, Flow, Modules, State), so the whole section was cut. The `browser.py` bullet is auth-relevant and reproduced here verbatim; the other two bullets (`fetch_posts.py`, `search_subreddits.py`) are salvaged in the `retrieval` and `discovery` area entries respectively — see those areas, not this file, for them.

- **browser.py** — headless mode requires `--headless=new`, NOT `options.headless = True`. `options.headless = True` adds old `--headless` (no-JS shell) — Reddit detects it and never sets `token_v2`. `--headless=new` (Chrome ≥112) runs the full Blink+V8 engine: real JS, real cookies, no window. UA override (`STEALTH_UA`) is also required — `--headless=new` sends `HeadlessChrome` in UA string without it, which Reddit uses as secondary detection. When `REDDIT_HEADED` is set neither flag is added (manual login setup only).

## Verification

`dev/auth/bg_launch.py`: 133 → 126 LOC (7 standalone comment lines removed). `dev/auth/headless_new.py`: 100 → 94 LOC (6 standalone comment lines removed). `ast.parse` succeeds pre- and post-edit for both. A line-by-line diff against the pre-edit copies shows only whole-line deletions of comment text — no code line was altered, reordered, or added.
