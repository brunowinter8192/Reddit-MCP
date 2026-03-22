# Browser Session

## Status Quo (IST)

Write operations (reply, delete, inbox) require authentication. The implementation uses pydoll to launch Chrome with a persistent session stored at `~/.reddit-mcp/session/`. A single global `_browser` / `_tab` instance is held in `browser.py`. Chrome starts headless by default; `REDDIT_HEADED` env var triggers headed mode for manual login. Anti-detection arguments are set (`--disable-blink-features=AutomationControlled`, `--use-gl=swiftshader`, etc.). Login state is verified on each write call by navigating to `reddit.com/` and checking the current URL against `LOGIN_REDIRECT_MARKERS`. If not logged in, the browser opens `reddit.com/login` and polls for up to `LOGIN_TIMEOUT=120s`. Stale Chrome processes using the same session dir are killed on server start via `pkill`.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Is pydoll stable enough for long-running MCP server sessions, or does the browser process degrade over time?
- Would a Reddit OAuth app (script/installed) with refresh tokens eliminate the need for a browser session entirely?

## Quellen

None yet.
