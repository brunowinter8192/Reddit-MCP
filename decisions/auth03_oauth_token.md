# OAuth Token

## Status Quo (IST)

`get_read_token()` and `get_read_headers()` in `client.py` provide a shared cached Bearer token for both `search_subreddits` and `index_subreddits`.

**Cache design:** disk cache at `~/.reddit-mcp/token_cache.json` (`{"token": "eyJ...", "minted_at": <unix>}`). On each call: load cache → decode JWT `exp` via stdlib `base64` + `json` (middle segment, no signature verification) → if `exp - now > 300s` return cached token; else mint fresh via `asyncio.run(_mint_token())` (headless Chrome session) → write cache.

**Token source:** `token_v2` cookie extracted from the browser session after `ensure_logged_in()`. Chrome runs `--headless=new` — no window opened during mint. Reddit's JS SPA sets `token_v2` only when the full Blink+V8 engine executes; `--headless=new` provides this. Old `--headless` (no-JS shell) never set the cookie.

**Safety margin:** 300s (5 min) before expiry.

## Evidenz

**Measured TTL:** 86400s = exactly 24h (measured 2026-06-02 via JWT decode of live-minted token: `iat`→`exp` = 86400s).

**Cache round-trip verified:** `get_read_token()` returns cached token without opening Chrome window when cache is valid.

**External pattern:** disk-caching `token_v2` is the convergent approach (sigcli, ItamarZand88 and others). No un-cacheable gotcha found — `token_v2` is a standard JWT, not a single-use token.

## Recommendation (SOLL)

Keep — 24h TTL with 300s margin covers all realistic usage patterns. No background refresh needed. Re-mint happens at most once per 24h; Chrome runs headless (`--headless=new`), no window.

## Offene Fragen

None — both prior open questions resolved:
- **Lifetime:** 24h exactly.
- **Caching:** disk cache with JWT `exp` decode is the correct approach and is now production.

## Quellen

None.
