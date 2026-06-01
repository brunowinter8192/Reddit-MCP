# src/reddit/

## Role

Reddit API integration layer. Provides 14 workflow functions (read + write) called by `cli.py`. Read workflows use public `www.reddit.com/*.json` endpoints with User-Agent auth; write workflows use `oauth.reddit.com` with a Bearer token extracted from a persistent pydoll browser session. Touch this package to change request logic, auth, output formatting, or add/remove subcommands.

## Public Interface

`__init__.py` is empty — no explicit exports. Entry via direct imports in `cli.py`:
```python
from src.reddit.<module> import <name>_workflow
```

## Flow

**Read (e.g. search_posts):**
`cli.py` → `search_posts_workflow(query, …)` → `get_headers()` (auth.py) + `requests.get` → `format_posts()` (formatting.py) → `list[TextContent]` → `cli.py` prints `result[0].text`

**Write (e.g. reply_to_post):**
`cli.py` → `asyncio.run(reply_to_post_workflow(…))` → `get_authenticated_tab()` (browser.py via client.py) → `get_token_v2()` → `requests.post` to `oauth.reddit.com` → `list[TextContent]`

## Modules

### auth.py (17 LOC)

**Purpose:** Builds the User-Agent header dict for read-only Reddit API requests.
**Reads:** `REDDIT_USER_AGENT` env var (optional); falls back to `MCP-Reddit/1.0 (Read-Only)`.
**Writes:** nothing.
**Called by:** `search_posts.py`, `index_subreddits.py`, `get_post_comments.py`, `get_hot_posts.py`, `get_top_posts.py`, `get_new_posts.py`, `get_rising_posts.py`, `get_user_posts.py`, `get_user_comments.py`, `search_subreddits.py`
**Calls out:** none (stdlib only)

---

### browser.py (110 LOC)

**Purpose:** Manages a persistent pydoll Chrome session for Reddit login; handles login persistence and anti-detection configuration.
**Reads:** `REDDIT_HEADED` env var (show browser window when set); session files in `~/.reddit-mcp/session/`.
**Writes:** session data to `~/.reddit-mcp/session/`.
**Called by:** `client.py`
**Calls out:** `pydoll`

---

### client.py (78 LOC)

**Purpose:** Shared constants, OAuth auth utilities, and query helpers. Provides `API_BASE`, `MAX_LIMIT`, `COMMENTS_MAX_LIMIT`, `INBOX_MAX_LIMIT`, `OAUTH_BASE`, `ALLOWED_SUBREDDITS` to workflow modules; provides `get_authenticated_tab()`, `get_token_v2()`, `build_auth_headers()` to write modules; provides `keyword_fallback()` to `search_subreddits.py` and `index_subreddits.py`.
**Reads:** browser session via `browser.py`; Reddit cookies for token extraction.
**Writes:** nothing.
**Called by:** all 14 workflow modules (`search_posts.py`, `index_subreddits.py`, `get_post_comments.py`, `get_hot_posts.py`, `get_top_posts.py`, `get_new_posts.py`, `get_rising_posts.py`, `get_user_posts.py`, `get_user_comments.py`, `search_subreddits.py`, `reply_to_post.py`, `reply_to_comment.py`, `delete_comment.py`, `get_inbox.py`)
**Calls out:** none (stdlib only; browser.py is an internal dependency)

---

### formatting.py (131 LOC)

**Purpose:** Shared output formatters for posts, comments, messages, and relative timestamps. Includes crosspost deduplication.
**Reads:** raw API response dicts.
**Writes:** nothing (returns formatted strings).
**Called by:** `search_posts.py`, `get_hot_posts.py`, `get_top_posts.py`, `get_new_posts.py`, `get_rising_posts.py`, `get_user_posts.py`, `get_user_comments.py`, `get_post_comments.py`, `search_subreddits.py`, `get_inbox.py`
**Calls out:** none (stdlib only)

---

### search_posts.py (43 LOC)

**Purpose:** Global Reddit post search across all subreddits.
**Reads:** `www.reddit.com/search.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### index_subreddits.py (337 LOC)

**Purpose:** Fan-out post search across N subreddits with per-sub keyword fallback → cross-batch dedup (post_id from filename + title-hash) + intra-batch F4A → fetch top-10 comments per net-new post → write MDs (title + selftext + tree-grouped comments, no metadata lines) → incremental RAG index. `--skip-index` skips the RAG step. Empty query guard returns error before token mint.
**Reads:** `oauth.reddit.com/r/{sub}/search` (OAuth Bearer, 1 call/sub, with keyword_fallback retry); `oauth.reddit.com/r/{sub}/comments/{id}` (sort=top limit=1000, 1 call/post, 1s sleep); existing `*.md` filenames in `RAG/data/documents/reddit_posts/` (post_id from stem split on `__`).
**Writes:** new `*.md` files to `RAG/data/documents/reddit_posts/`; invokes `workflow.py index-dir` subprocess (unless `--skip-index`); logs per-sub (`keyword_level`, `posts_found`) and per-post (`comments_fetched`, `top10`, `md_bytes`) metrics to `src/logs/reddit_mcp.log`.
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`, `subprocess`, `pydoll` (via `src.reddit.client` for OAuth headed-Chrome token)

**Gotchas:**
- `os.environ['REDDIT_HEADED']='1'` set at **module load**. Any import of this module triggers headed Chrome on first workflow call. Headless mode silently fails — Reddit blocks JS, `token_v2` never set (see `decisions/OldThemes/reddit_oauth_headed_auth/`).
- `asyncio.run(_mint_token())` is incompatible with callers already inside an async event loop.
- `_fetch` closure in `fetch_all_subs()` uses `_sub=sub` default-arg to capture per-iteration sub value (avoids late-binding closure bug).

---

### get_post_comments.py (154 LOC)

**Purpose:** Retrieves post details and comment tree; supports focus mode for a single comment subtree.
**Reads:** `www.reddit.com/r/{sub}/comments/{id}.json` (GET). Optional `comment_id` for focus mode; `context` (0-8) for parent depth.
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_hot_posts.py (30 LOC)

**Purpose:** Fetches currently trending posts from a subreddit.
**Reads:** `www.reddit.com/r/{subreddit}/hot.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_top_posts.py (30 LOC)

**Purpose:** Fetches highest-scoring posts from a subreddit over a time window.
**Reads:** `www.reddit.com/r/{subreddit}/top.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_rising_posts.py (30 LOC)

**Purpose:** Fetches posts gaining early traction in a subreddit.
**Reads:** `www.reddit.com/r/{subreddit}/rising.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_new_posts.py (30 LOC)

**Purpose:** Fetches most recent posts from a subreddit (chronological).
**Reads:** `www.reddit.com/r/{subreddit}/new.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_user_posts.py (30 LOC)

**Purpose:** Fetches all submitted posts by a specific Reddit user.
**Reads:** `www.reddit.com/user/{username}/submitted.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_user_comments.py (30 LOC)

**Purpose:** Fetches all comments by a specific Reddit user.
**Reads:** `www.reddit.com/user/{username}/comments.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### search_subreddits.py (74 LOC)

**Purpose:** Searches for subreddit communities by topic (name, title, description). Uses `keyword_fallback()` from `client.py`: 3-keyword cap, drop-from-back retry on 0 results, empty-query guard.
**Reads:** `www.reddit.com/subreddits/search.json` (GET).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

**Gotchas:**
- `s.get('subscribers') or 0` / `s.get('created_utc') or 0` — Reddit returns `null` (not absent) for private/quarantine/u_-subs. `.get(key, default)` does NOT apply the default when the key exists with `None` value; `or 0` handles both absent and null.

---

### reply_to_post.py (76 LOC)

**Purpose:** Posts a top-level comment on a Reddit post via OAuth API; dry-run default (confirm=False).
**Reads:** ALLOWED_SUBREDDITS allowlist from `client.py`; bearer token from browser session.
**Writes:** POST to `oauth.reddit.com/api/comment`.
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### reply_to_comment.py (76 LOC)

**Purpose:** Replies to an existing Reddit comment via OAuth API; dry-run default (confirm=False).
**Reads:** ALLOWED_SUBREDDITS allowlist from `client.py`; bearer token from browser session.
**Writes:** POST to `oauth.reddit.com/api/comment` (thing_id prefix `t1_`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### delete_comment.py (32 LOC)

**Purpose:** Deletes own Reddit comment via OAuth API.
**Reads:** bearer token from browser session.
**Writes:** POST to `oauth.reddit.com/api/del`.
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

### get_inbox.py (33 LOC)

**Purpose:** Fetches Reddit inbox messages (replies, DMs, mentions) via OAuth API.
**Reads:** `oauth.reddit.com/message/{where}` (GET); bearer token from browser session.
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

---

## API Endpoints

### Read (no OAuth, via `https://www.reddit.com`)

| CLI Command | HTTP Method | Endpoint | Module |
|-------------|-------------|----------|--------|
| search_posts | GET | `/search.json` | search_posts.py |
| index_subreddits | GET | `/r/{subreddit}/search.json` (one call per sub) | index_subreddits.py |
| get_post_comments | GET | `/r/{subreddit}/comments/{post_id}.json` | get_post_comments.py |
| get_hot_posts | GET | `/r/{subreddit}/hot.json` | get_hot_posts.py |
| get_top_posts | GET | `/r/{subreddit}/top.json` | get_top_posts.py |
| get_rising_posts | GET | `/r/{subreddit}/rising.json` | get_rising_posts.py |
| get_new_posts | GET | `/r/{subreddit}/new.json` | get_new_posts.py |
| get_user_posts | GET | `/user/{username}/submitted.json` | get_user_posts.py |
| get_user_comments | GET | `/user/{username}/comments.json` | get_user_comments.py |
| search_subreddits | GET | `/subreddits/search.json` | search_subreddits.py |

### Write (OAuth Bearer via `https://oauth.reddit.com`, browser session auth)

| CLI Command | HTTP Method | Endpoint | Module |
|-------------|-------------|----------|--------|
| reply_to_post | POST | `/api/comment` | reply_to_post.py |
| reply_to_comment | POST | `/api/comment` | reply_to_comment.py |
| delete_comment | POST | `/api/del` | delete_comment.py |
| get_inbox | GET | `/message/{where}` | get_inbox.py |
