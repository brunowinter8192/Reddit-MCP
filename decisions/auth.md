# Authentication

## Status Quo (IST)

### Read path
All read operations use OAuth Bearer auth (`Authorization: Bearer {token_v2}`). `www.reddit.com` is IP-blocked host-wide (403); the UA-only path is dead, `auth.py` deleted. `search_subreddits` and `index_subreddits` both call `get_read_headers()` from `client.py`, which returns cached Bearer headers.

### Browser session
pydoll launches Chrome (standard `subprocess.Popen` via pydoll, no custom launcher) with a persistent session at `~/.reddit-cli/session/`. Single global `_browser` / `_tab` in `browser.py`. Default mode: `--headless=new` (Chrome ≥112; full Blink+V8, real JS, no window) + `STEALTH_UA` override (`Mozilla/5.0 … Chrome/136.0.0.0 Safari/537.36`) to replace the `HeadlessChrome` UA string that Reddit detects. `REDDIT_HEADED` env var skips headless for manual login setup only (no headless flags added). Anti-detection: `--disable-blink-features=AutomationControlled`, `--use-gl=swiftshader`, `--disable-reading-from-canvas`, `webrtc_leak_protection`. Login state verified by URL check against `LOGIN_REDIRECT_MARKERS`; polls `reddit.com/login` up to `LOGIN_TIMEOUT=120s` if not logged in.

Browser lifetime: Chrome is **stopped immediately after the token is minted** via a `try/finally` in `_mint_token()` (`client.py`) that calls `close_browser()` (`_browser.stop()` → CDP `Browser.close` + SIGTERM), on both success and exception paths. Stale Chrome processes from crash/SIGKILL scenarios (where `finally` could not run) are killed via `pkill` on the `user-data-dir` path at the next `get_browser_tab()` call.

### OAuth token cache
`get_read_token()` and `get_read_headers()` in `client.py` provide a shared cached Bearer token for both `search_subreddits` and `index_subreddits`. Cache design: disk cache at `~/.reddit-cli/token_cache.json` (`{"token": "eyJ...", "minted_at": <unix>}`). On each call: load cache → decode JWT `exp` via stdlib `base64` + `json` (middle segment, no signature verification) → if `exp - now > 300s` return cached token; else mint fresh via `asyncio.run(_mint_token())` → write cache. Token source: `token_v2` cookie extracted from the browser session after `ensure_logged_in()`; Reddit's JS SPA sets `token_v2` only when the full Blink+V8 engine executes (`--headless=new` provides this; old `--headless` never set the cookie). Safety margin: 300s (5 min) before expiry.

## Evidenz

- **Read path:** `www.reddit.com` 403 block observed in production — all public JSON endpoints unreachable without OAuth.
- **OAuth token:** measured TTL 86400s = exactly 24h (2026-06-02, via JWT decode of a live-minted token: `iat`→`exp` = 86400s). Cache round-trip verified — `get_read_token()` returns the cached token without opening Chrome when the cache is valid. External pattern: disk-caching `token_v2` is the convergent approach (sigcli, ItamarZand88, and others); `token_v2` is a standard JWT, not a single-use token.
- **Browser session / headless:** process trail in `decisions/OldThemes/auth/` — `background_chrome_launch.md` (launch wiring + `--headless=new` validation), `browser_cleanup_leak.md` (mint-path leak fix), `2026-05-29_headless_detection_token_blocker.md` (superseded old-`--headless` blocker).

## Offene Fragen

- Is pydoll stable enough for long-running MCP server sessions, or does the browser process degrade over time?
- Would a Reddit OAuth app (script/installed) with refresh tokens eliminate the need for a browser session entirely?
