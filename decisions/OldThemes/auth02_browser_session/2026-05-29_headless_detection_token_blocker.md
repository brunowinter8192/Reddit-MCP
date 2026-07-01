# Reddit OAuth Auth — Headless Detection & token_v2 Blocker — 2026-05-29

## What we did

Investigated why the comments probe could not authenticate against Reddit's API and why
`get_token_v2(tab)` raised `ValueError: token_v2 cookie not found`. This was a prerequisite
for running the single-call top-N stability probe.

## What we found

### Symptom chain (in order of discovery)

**1. Public JSON endpoint IP-blocked.**
`GET https://www.reddit.com/r/ClaudeAI/comments/1q3t579.json` → HTTP 403, HTML body
"whoa there, pardner! Your request has been blocked due to a network policy." Affects both
the bot UA (`MCP-Reddit/1.0`) and the production browser UA (`Mozilla/5.0 ...`). IP-level
block, not UA-level. The prior probe (`01_fetch_inspect.py`, 35 calls on 2026-05-28) likely
triggered it.

**2. `auth.py` read-path uses the same blocked UA.**
`src/reddit/auth.py` `get_headers()` → `{"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}` — no
auth token, hits `www.reddit.com` → 403 on blocked IP. Not viable.

**3. OAuth path — `get_token_v2` failed with `token_v2 cookie not found`.**
`src/reddit/client.py` `get_token_v2(tab)` iterates `tab.get_cookies()` looking for a cookie
named `token_v2`. Diagnostic: Chrome started, `check_login()` returned `True` (URL stayed on
`https://www.reddit.com/` without `/login`), yet only 8 cookies were present:
`__stripe_mid`, `csv`, `edgebucket`, `eu_cookie`, `g_state`, `loid`, `reddit_session`,
`reddit_supported_media_codecs` — no `token_v2`.

**4. Root cause: headless Chrome → Reddit serves no-JS shell → token_v2 never set.**
Diagnostic with page inspection:
- Headless: `<head>` empty, 0 script tags, 0 network resource entries, 17 DOM elements total,
  190 KB of outerHTML that is entirely inline CSS. Reddit detects the automation fingerprint
  and serves a JavaScript-free fallback page.
- `check_login()` still returns `True` because it only checks the URL string for
  `/login`/`/register` markers — it does not verify that the SPA actually rendered.
- Because JavaScript never runs, the Reddit SPA's OAuth init flow never fires, so
  `token_v2` is never written to the cookie store.

**5. Headed Chrome fixes it.**
Setting `os.environ['REDDIT_HEADED'] = '1'` before importing `src/reddit/browser.py` causes
`build_options()` to launch Chrome with `headless=False`. With a visible browser:
- 52–53 script tags loaded in < 2 s
- `token_v2` cookie set, length 1309, prefix `eyJhbGciOi…` (JWT)
- `get_token_v2(tab)` returns successfully

**Note on `script#data`:** The `trevorhobenshield/reddit-api-client` reference describes
extracting `data['user']['session']['accessToken']` from a `<script id="data">` element.
This element does NOT exist in Reddit's current redesign (new.reddit.com / shreddit). That
library targets the old Reddit layout. Reddit's current headed SPA sets `token_v2` as a
cookie directly — `get_token_v2(tab)` reading the cookie is the correct approach.

**6. `oauth.reddit.com` serves comment listings with the web Bearer token.**
`GET https://oauth.reddit.com/r/ClaudeAI/comments/1q3t579` with
`Authorization: Bearer {token_v2}` + `User-Agent: Mozilla/5.0 …` + `sort=top, limit=5,
raw_json=1` → HTTP 200, 24.7 KB JSON, `num_comments=442`, valid `t1` comments.
The OAuth endpoint accepts the web session Bearer token for public read operations.

## Production implications

| Implication | Detail |
|---|---|
| **Headed required** | `os.environ['REDDIT_HEADED'] = '1'` must be set before `browser.py` is imported. The production MCP server presumably sets this at launch (or the user starts it headed). |
| **Headless background mode is broken** | Any process that starts Chrome headlessly (e.g. cron, CI, server without display) will silently fail to obtain `token_v2`. `check_login()` will return `True` (false positive) while no token is ever set. |
| **`check_login()` is insufficient** | It checks URL only. A correct liveness check must also verify that `token_v2` is present in cookies after page load. |
| **Public www.reddit.com is blocked** | `src/reddit/auth.py`'s `get_headers()` (UA-only, no token) hits `www.reddit.com` — broken on this IP. All reads must go through `oauth.reddit.com` with Bearer token. |
| **`oauth.reddit.com` accepts web token** | The `token_v2` JWT obtained from the headed web session works for public read endpoints (`/r/{sub}/comments/`, `/api/morechildren`). No separate OAuth application registration needed. |

## dev/ scripts used

- `dev/comments_probe/02_single_call_topn_stability.py` — probe that validated the full
  headed → token → oauth.reddit.com → comment-listing pipeline as part of its execution.
- Diagnostic one-shot scripts during investigation (not committed — ran in `/tmp/`):
  `token_diag.txt`, `token_diag2.txt`, `token_diag3.txt`, `token_headed.txt` etc.
