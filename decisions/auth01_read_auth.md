# Read Authentication

## Status Quo (IST)

All read operations use a simple User-Agent header only — no API key, no OAuth. `auth.py` reads `REDDIT_USER_AGENT` from environment (default: `MCP-Reddit/1.0 (Read-Only)`) and returns it as a dict. The public Reddit JSON API (`www.reddit.com/*.json`) is used directly without authentication. `requests.get()` calls receive these headers via `get_headers()`.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Does the default User-Agent string trigger rate limiting or CAPTCHAs under load?
- Would registering a Reddit app (script OAuth) for reads increase rate limits beyond the anonymous tier?

## Quellen

None yet.
