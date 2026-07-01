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
| Wiring B: `open -gj` + `_setup_ws_address()` + `new_tab()` | Excluded — focus steal | Token minted but user confirmed Chrome windows appeared in foreground; macOS Chrome self-activates regardless of LaunchServices flags |
| `--headless=new` + stealth flags | **Confirmed** | Token minted (length=1306, JWT), no window (headless), clean shutdown, standard pydoll `start()` flow |

## Scripts

### `bg_launch.py`

Wiring B probe (superseded): launch Chrome via `open -g -j` + off-screen position, poll CDP, attach via `_setup_ws_address()` + `new_tab()`, 5s observation window. Token minted but focus steal observed — approach discarded. Console-only, no report file.

```bash
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python dev/bg_chrome_probe/bg_launch.py
```

### `headless_new.py`

**Current solution probe:** `--headless=new` + stealth flags + session reuse. Standard pydoll `Chrome(options)` + `start()` flow — no extra plumbing. Confirms token_v2 minted in new headless mode. Console-only, no report file.

```bash
/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit/.venv/bin/python dev/bg_chrome_probe/headless_new.py
```

Expected output: `✓ token_v2 obtained — length=1306, prefix=eyJhbGciOiJS...` + `RESULT: SUCCESS`.
