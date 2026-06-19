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

## Wiring B Superseded — open -gj Fails

User confirmed: Chrome windows appeared in the foreground despite `open -gj` + off-screen position. macOS Chrome activates itself on startup regardless of LaunchServices flags. Wiring B is not viable.

---

## Phase 2: --headless=new Test

**Hypothesis:** `--headless=new` (Chrome's new headless mode, introduced ~116) runs the full Blink+V8 engine with real JS — unlike old `--headless` (no-JS shell). The earlier no-token finding was on old headless only. Reddit may not block new headless if the UA string and webdriver flag are masked.

**Script:** `dev/bg_chrome_probe/02_headless_new.py`

**Flags tested:**
- `--headless=new` — full engine, no window (added via `add_argument`, NOT via `options.headless=True` which adds old flag)
- `--disable-blink-features=AutomationControlled` — hides `navigator.webdriver`
- `--user-agent=Mozilla/5.0 (Macintosh; ...) Chrome/136.0.0.0 Safari/537.36` — replaces `HeadlessChrome` UA string
- `--use-gl=swiftshader`, `--disable-reading-from-canvas`, `--disable-features=AudioServiceOutOfProcess`
- Session dir reused (`~/.reddit-cli/session/`) — login cookies present

**Run (2026-06-02):**
- Chrome started on port 9257 in 1s, initial tab attached immediately (standard pydoll `start()` flow)
- `Navigation complete: https://www.reddit.com/` in ~2s
- **`token_v2` obtained — length=1306, prefix=`eyJhbGciOiJS` (JWT, valid)**
- `browser.stop()` → SIGTERM on pid=82349, both WS connections closed 1000/OK, process clean

## Conclusion: --headless=new is the Fix

No window, no focus steal (headless has no UI surface). Token mints. Startup faster (~3s total vs 6s+ headed). Cleanup identical to current production path (`browser.stop()`). No extra plumbing (`_setup_ws_address`, CDP port poll, `new_tab` dance) needed — standard `Chrome(options)` + `start()` flow.

**Ported and validated (2026-06-02):**
- `src/reddit/browser.py` `build_options()`: `options.headless = not REDDIT_HEADED` removed; replaced with `options.add_argument("--headless=new")` + `STEALTH_UA` arg when not headed.
- `src/reddit/index_subreddits.py`: `os.environ['REDDIT_HEADED'] = '1'` removed (was required only because old headless was broken).
- Production-path validation: `get_read_token()` via `src/reddit/client.py` with cold cache → token minted, `length=1306`, `prefix=eyJhbGciOiJS`, Chrome process confirmed `--headless=new` in args, no window, clean exit.

**Superseded finding:** `decisions/OldThemes/reddit_oauth_headed_auth/2026-05-29_headless_detection_token_blocker.md` — "Headed required / headless blocks token_v2" — was true for OLD `--headless` only. `--headless=new` with stealth UA is not detected by Reddit's JS-blocking mechanism.
