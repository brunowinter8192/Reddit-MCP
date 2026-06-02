# Background Chrome Launch — Investigation

## Approach Chosen

**Wiring B**: pre-launch Chrome via `open -gj`, poll CDP readiness, attach pydoll via `browser._setup_ws_address()` + `browser.new_tab()`.

Wiring A (inject custom `process_creator` into pydoll) was rejected:
- `Chrome.__init__` → `Browser.__init__` hardcodes `BrowserProcessManager()` with no `process_creator` arg (`chromium/base.py:105`). Injection requires monkey-patching.
- `open -gj` exits immediately; pydoll would hold a Popen to the dead `open` process, not Chrome. `stop_process()` would SIGTERM nothing — Chrome leaks on cleanup.

Wiring B avoids both problems: no pydoll process management, clean CDP shutdown.

## What the Probe Showed

**Script:** `dev/bg_chrome_probe/01_bg_launch.py`

**Run (2026-06-02):**
- Chrome up on CDP port 9300 after 2s (within the 25s poll timeout)
- `_setup_ws_address()` + `new_tab(url="https://www.reddit.com/")` succeeded
- Reddit page loaded: `Navigation complete: https://www.reddit.com/`
- `token_v2` obtained — length=1306, prefix=`eyJhbGciOiJS` (JWT format, valid)
- 5s observation window completed (user observation: no window or focus steal — TBC)
- `browser.stop()` sent `Browser.close` via CDP → both WS connections closed with code 1000 (OK)
- Chrome process exited; port 9300 clear post-run

**First-run failure:** `browser.connect()` raised `IndexError: list index out of range` because Chrome launched with `-j` (hidden) has 0 page-type targets at initial CDP connect. `Target.getTargets` via CDP returned nothing at that instant (race between Chrome process start and tab creation). Fix: replaced `browser.connect()` (which does `tabs[0]`) with `_setup_ws_address()` + `browser.new_tab()` — creates a fresh tab via CDP instead of depending on pre-existing tabs.

## Detach / Cleanup Behavior

`open -gj` exits immediately; Chrome detaches and runs independently. CDP poll (`/json/version`) confirms readiness before pydoll attaches — no race condition in the final script. `browser.stop()` terminates Chrome cleanly via `Browser.close` CDP command. `_browser_process_manager._process` is `None` (no Popen stored), so `stop_process()` is a no-op. Fallback pkill on the debug port is coded but was not needed.

## Ready to Port to `src/browser.py`?

**Yes, with one decision point:**

The port to `src/browser.py` replaces the `Chrome(build_options())` + `_browser.start()` path with:
1. `kill_stale_chrome()` (already exists)
2. `subprocess.Popen(['open', '-g', '-j', '-a', 'Google Chrome', '--args', ...flags])` + `wait_for_cdp(PORT)`
3. `browser = Chrome(build_options(), connection_port=PORT)`
4. `await browser._setup_ws_address(ws_url)` + `tab = await browser.new_tab(url=FEED_URL)`

**Open question**: user must confirm no window or focus steal was observed during the 5s window before the port to `src/` is approved.

`_setup_ws_address()` is a protected method — acceptable for an internal helper module, not a concern for `src/` code.
