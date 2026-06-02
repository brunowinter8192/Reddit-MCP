# Browser Session

## Status Quo (IST)

pydoll launches Chrome (standard `subprocess.Popen` via pydoll, no custom launcher) with a persistent session at `~/.reddit-mcp/session/`. Single global `_browser` / `_tab` in `browser.py`. Default mode: `--headless=new` (Chrome ≥112; full Blink+V8, real JS, no window) + `STEALTH_UA` override (`Mozilla/5.0 … Chrome/136.0.0.0 Safari/537.36`) to replace `HeadlessChrome` UA string that Reddit detects. `REDDIT_HEADED` env var skips headless for manual login setup only (no headless flags added). Anti-detection: `--disable-blink-features=AutomationControlled`, `--use-gl=swiftshader`, `--disable-reading-from-canvas`, `webrtc_leak_protection`. Login state verified by URL check against `LOGIN_REDIRECT_MARKERS`; polls `reddit.com/login` up to `LOGIN_TIMEOUT=120s` if not logged in. Stale Chrome processes killed via `pkill` on `user-data-dir` path.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Is pydoll stable enough for long-running MCP server sessions, or does the browser process degrade over time?
- Would a Reddit OAuth app (script/installed) with refresh tokens eliminate the need for a browser session entirely?

## Quellen

None yet.
