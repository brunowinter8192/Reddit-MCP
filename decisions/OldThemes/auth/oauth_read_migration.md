# OAuth Read Migration + Lean-Down — Design Record

## Lean-Down Rationale

`www.reddit.com` is IP-blocked host-wide (403). All 8 read tools using `API_BASE` + UA-only auth are dead regardless of any code change. The 4 write tools (`reply_to_post`, `reply_to_comment`, `delete_comment`, `get_inbox`) are removed by explicit user decision — the system collapses to a research pipe, not a write tool. Result: 14 → 2 CLI tools.

## Removed Modules (12 total)

**8 read tools (www-blocked, dead):**
`search_posts.py`, `get_post_comments.py`, `get_hot_posts.py`, `get_top_posts.py`, `get_rising_posts.py`, `get_new_posts.py`, `get_user_posts.py`, `get_user_comments.py`

**4 write tools (user decision):**
`reply_to_post.py`, `reply_to_comment.py`, `delete_comment.py`, `get_inbox.py`

## Dead-Code Removal (grep-verified)

**`auth.py` → DELETE entire file.**
`get_headers()` (UA-only) consumed only by removed modules + `search_subreddits` (migrating to OAuth). Zero survivors post-removal.

**`formatting.py` → TRIM to `time_ago()` only.**

| Function | Verdict |
|---|---|
| `time_ago()` | KEEP — `search_subreddits.py` `format_subreddits()` uses it |
| `dedup_posts()` | DELETE — only called by `format_posts()` |
| `format_posts()` | DELETE — only consumed by removed tools |
| `format_comments()` | DELETE — only consumed by `get_user_comments` (removed) |
| `format_messages()` | DELETE — only consumed by `get_inbox` (removed) |

**`client.py` constants → DELETE:**
- `API_BASE` — zero consumers after removal + OAuth migration of `search_subreddits`
- `COMMENTS_MAX_LIMIT` — only `get_post_comments` (removed)
- `INBOX_MAX_LIMIT` — only `get_inbox` (removed)
- `ALLOWED_SUBREDDITS` — only `reply_to_post`, `reply_to_comment` (removed)

**`client.py` constants → KEEP:**
- `OAUTH_BASE` — `index_subreddits` + `search_subreddits` (post-migration)
- `USER_AGENT` — used internally by `build_auth_headers()`
- `MAX_LIMIT` — `search_subreddits` uses `min(limit, MAX_LIMIT)` for subreddit limit cap

## OAuth Endpoint for `search_subreddits`

Current (blocked): `www.reddit.com/subreddits/search.json` + UA-only `get_headers()`
Target: `oauth.reddit.com/subreddits/search` + Bearer headers from `get_read_headers()`

Params unchanged: `q`, `sort`, `limit`, `raw_json=1`. Pattern consistent with `index_subreddits`'s use of `oauth.reddit.com/r/{sub}/search` (OAuth endpoints have no `.json` suffix).

## Token Cache Design

### Rationale

Currently `index_subreddits` mints a fresh token on every call via headed Chrome (`asyncio.run(_mint_token())`). After OAuth migration, `search_subreddits` also needs a token. Two OAuth consumers → Chrome window on every CLI call without a cache. Unacceptable UX.

### gh-search findings (Opus-run)

External pattern is convergent: cookie→Bearer→disk-cache is used by sigcli, ItamarZand88, others. No un-cacheable gotcha found — `token_v2` is a standard cacheable JWT, not a single-use token.

### Implementation

**Location:** new functions `get_read_token()` + `get_read_headers()` in `client.py`.
**Cache file:** `~/.reddit-cli/token_cache.json` — consistent with existing `~/.reddit-cli/session/` dir.
**Cache content:** `{"token": "eyJ...", "minted_at": <unix>}`

**JWT exp decode — stdlib only, no signature verification:**
```python
import base64, json
segment = token.split('.')[1]
segment += '=' * (-len(segment) % 4)   # fix base64url padding
exp = json.loads(base64.b64decode(segment)).get('exp', 0)
```

**Safety margin:** 300 s (5 min) before expiry → re-mint if `exp - time.time() < 300`.

**Flow:**
```
get_read_token():
  if cache exists:
    token = load cache
    exp = decode JWT exp
    if exp - now > 300: return token   # cache hit
  token = asyncio.run(_mint_token())   # Chrome mint
  write cache
  return token
```

**Both callers use `get_read_headers()`:**
- `search_subreddits_workflow()` — replaces `get_headers()` (UA-only, gone)
- `index_subreddits_workflow()` — replaces per-call `asyncio.run(_mint_token())` + `build_auth_headers(token)` block

### Measured TTL

**86400s = exactly 24h** (measured 2026-06-02: live mint via headed Chrome, JWT decoded, `exp - iat = 86400`). Not short — 24h TTL makes disk caching unambiguously beneficial. Safety margin of 300s is conservative relative to the TTL.

## Decision-File Plan

**DELETE:** `decisions/retrieval03_user_data.md`, `decisions/retrieval04_inbox.md`, `decisions/write01_guardrails.md`, `decisions/write02_write_operations.md`

**TRIM:**
- `retrieval01_post_search.md` — remove "Other post-search and listing tools" Current State paragraph
- `retrieval02_comment_tree.md` — remove standalone `get_post_comments_workflow` Current State paragraphs; keep pipe-comment Open Questions (truncation/selection-strategy deferred eval); remove only MIN_SCORE/DEPTH UX questions
- `formatting01_output.md` — Current State stripped to `time_ago()` + subreddit formatter

**UPDATE Current State / crystallize Target:**
- `discovery01_search_subreddits.md` — OAuth + cached Bearer
- `auth01_read_auth.md` — Current State: OAuth Bearer (www.reddit.com blocked); crystallize Target
- `auth03_oauth_token.md` — Current State: disk cache + JWT exp + measured TTL; crystallize Target
- `delivery01_cli_tools.md` — Current State: 2 CLI subcommands (no server.py exists)
