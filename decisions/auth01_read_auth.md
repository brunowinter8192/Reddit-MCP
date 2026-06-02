# Read Authentication

## Status Quo (IST)

All read operations use OAuth Bearer auth (`Authorization: Bearer {token_v2}`). `www.reddit.com` is IP-blocked host-wide (403); the UA-only path is dead. `auth.py` deleted. `search_subreddits` and `index_subreddits` both call `get_read_headers()` from `client.py`, which returns cached Bearer headers (see `decisions/auth03_oauth_token.md` for cache design).

## Evidenz

`www.reddit.com` 403 block observed in production — all public JSON endpoints unreachable without OAuth.

## Recommendation (SOLL)

Keep — OAuth Bearer via `get_read_headers()` is the correct production path. UA-only anonymous auth is not viable on this host. No further change needed.

## Offene Fragen

None — OAuth Bearer resolves both prior open questions (rate limiting, auth tier). Reddit's web session token operates at the logged-in tier.

## Quellen

None.
