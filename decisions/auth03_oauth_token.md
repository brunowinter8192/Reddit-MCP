# OAuth Token

## Status Quo (IST)

`client.py` extracts the `token_v2` cookie from the Chrome session via `tab.get_cookies()`. This cookie is Reddit's internal Bearer token. It is used as `Authorization: Bearer {token}` for all OAuth API calls to `oauth.reddit.com`. The token is fetched fresh on every write operation (no caching). `get_authenticated_tab()` ensures the browser is logged in before token extraction.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- What is the lifetime of `token_v2`? Does it expire mid-session and require re-login?
- Should the token be cached with an expiry check to avoid cookie lookup overhead on every call?

## Quellen

None yet.
