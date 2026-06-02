# dev/bg_chrome_probe/

## Problem

Chrome launched via pydoll's default `subprocess.Popen` activates on macOS (steals focus, visible window). The project requires a headed Chrome session (headless blocked by Reddit — no JS → no `token_v2` cookie). Goal: launch Chrome in the background (no focus steal, no visible window) while still rendering so the token mints.

Production status quo: `browser.py` uses `Chrome(build_options())` + `await _browser.start()`, which pops a foreground Chrome window.

## Investigation

### Code Analysis

| File | Finding |
|---|---|
| `src/reddit/browser.py:69` | `_browser = Chrome(build_options()); _tab = await _browser.start()` — default Popen launch, no background handling |
| `pydoll/browser/managers/browser_process_manager.py:18` | `process_creator` param exists but not propagated through `Chrome.__init__` |
| `pydoll/browser/chromium/base.py:105` | `self._browser_process_manager = BrowserProcessManager()` — hardcoded, no injection point |
| `pydoll/browser/chromium/base.py:137` | `Browser.connect(ws_address)` — attach to already-running browser, no process management |
| `pydoll/browser/options.py:95` | `add_argument()` — off-screen position injected here |

### Hypotheses

| Hypothesis | Status | Evidence |
|---|---|---|
| Wiring A: inject `process_creator` into pydoll | Excluded | `Chrome.__init__` hardcodes `BrowserProcessManager()`, no injection path without monkey-patch; `open` exit breaks Popen tracking |
| Wiring B: launch Chrome via `open -gj`, attach via `browser.connect()` | Partially excluded | `connect()` does `tabs[0]` → IndexError when Chrome has no initial page targets (race with `-j` flag) |
| Wiring B': `_setup_ws_address()` + `browser.new_tab()` | **Confirmed** | Token minted, clean shutdown, no process leak |

## Scripts

### `01_bg_launch.py`

Standalone probe: launch Chrome via `open -g -j` (background, hidden) with off-screen position args, poll CDP readiness, attach via `_setup_ws_address()`, open Reddit via `new_tab()`, extract `token_v2`, hold 5s for human observation, close.

```bash
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python dev/bg_chrome_probe/01_bg_launch.py
```

Expected output: `✓ token_v2 obtained — length=1306, prefix=eyJhbGciOiJS...` + `RESULT: SUCCESS`.
