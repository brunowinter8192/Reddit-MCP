# src/reddit/

## Role

Reddit API integration layer. Provides 2 workflow functions called by `cli.py`: `search_subreddits_workflow` and `index_subreddits_workflow`. Both use `oauth.reddit.com` with a cached Bearer token (`get_read_headers()` in `client.py`). `www.reddit.com` is IP-blocked; UA-only auth is dead. Touch this package to change OAuth logic, token caching, output formatting, or drilldown pipe behavior.

## Public Interface

`__init__.py` is empty — no explicit exports. Entry via direct imports in `cli.py`:
```python
from src.reddit.<module> import <name>_workflow
```

## Flow

**search_subreddits:**
`cli.py` → `search_subreddits_workflow(query, …)` → `keyword_fallback()` → `fetch_subreddit_search()` → `get_read_headers()` (client.py, cached token) → `oauth.reddit.com/subreddits/search` → `format_subreddits()` → `list[TextContent]`

**index_subreddits:**
`cli.py` → `index_subreddits_workflow(query, subs, …)` → `get_read_headers()` (client.py, cached token) → per-sub `fetch_sub_posts()` with `keyword_fallback()` → dedup → `fetch_all_comments()` → `write_new_posts()` → `run_index()` → `list[TextContent]`

## Modules

### browser.py (120 LOC)

**Purpose:** Manages a persistent pydoll Chrome session for Reddit login; handles login persistence and anti-detection configuration.
**Reads:** `REDDIT_HEADED` env var (headed window for manual login setup when set); session files in `~/.reddit-mcp/session/`.
**Writes:** session data to `~/.reddit-mcp/session/`.
**Called by:** `client.py`
**Calls out:** `pydoll`

**Gotcha — headless mode requires `--headless=new`, NOT `options.headless = True`:**
`options.headless = True` adds old `--headless` (no-JS shell) — Reddit detects it and never sets `token_v2`. `--headless=new` (Chrome ≥112) runs the full Blink+V8 engine: real JS, real cookies, no window. UA override (`STEALTH_UA`) is also required — `--headless=new` sends `HeadlessChrome` in UA string without it, which Reddit uses as secondary detection. When `REDDIT_HEADED` is set neither flag is added (manual login setup only).

---

### client.py (87 LOC)

**Purpose:** Shared constants, cached OAuth token, and query helpers. Provides `OAUTH_BASE`, `MAX_LIMIT` to workflow modules; provides `get_read_token()`, `get_read_headers()` (disk-cached Bearer, JWT exp check, 300s margin), `get_authenticated_tab()`, `get_token_v2()`, `build_auth_headers()`, `keyword_fallback()`.
**Reads:** `~/.reddit-mcp/token_cache.json` (cached token); browser session via `browser.py` on cache miss.
**Writes:** `~/.reddit-mcp/token_cache.json` on fresh mint.
**Called by:** `search_subreddits.py`, `index_subreddits.py`
**Calls out:** none (stdlib only; browser.py is an internal dependency)

---

### formatting.py (18 LOC)

**Purpose:** `time_ago()` — converts Unix timestamps to relative strings (m/h/d/mo/y ago).
**Reads:** nothing.
**Writes:** nothing (returns str).
**Called by:** `search_subreddits.py`
**Calls out:** none (stdlib only)

---

### index_subreddits.py (325 LOC)

**Purpose:** Fan-out post search across N subreddits with per-sub keyword fallback → cross-batch dedup (post_id from filename + title-hash) + intra-batch F4A → fetch top-10 comments per net-new post → write MDs (title + selftext + tree-grouped comments, no metadata lines) → incremental RAG index. `--skip-index` skips the RAG step. Empty query guard returns error before token acquisition.
**Reads:** `oauth.reddit.com/r/{sub}/search` (cached Bearer, 1 call/sub, with keyword_fallback retry); `oauth.reddit.com/r/{sub}/comments/{id}` (sort=top limit=1000, 1 call/post, 1s sleep); existing `*.md` filenames in `RAG/data/documents/reddit_posts/`.
**Writes:** new `*.md` files to `RAG/data/documents/reddit_posts/`; invokes `workflow.py index-dir` subprocess (unless `--skip-index`); logs per-sub (`keyword_level`, `posts_found`) and per-post (`comments_fetched`, `top10`, `md_bytes`) to `src/logs/reddit_mcp.log`.
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`, `subprocess`, `pydoll` (via `client.py` on token cache miss)

**Gotchas:**
- `_fetch` closure in `fetch_all_subs()` uses `_sub=sub` default-arg to capture per-iteration sub value (avoids late-binding closure bug).

---

### search_subreddits.py (73 LOC)

**Purpose:** Searches for subreddit communities by topic via `oauth.reddit.com/subreddits/search`. Uses `keyword_fallback()`: 3-keyword cap, drop-from-back retry on 0 results, empty-query guard.
**Reads:** `oauth.reddit.com/subreddits/search` (cached Bearer).
**Writes:** nothing (returns `list[TextContent]`).
**Called by:** `cli.py`
**Calls out:** `requests`, `mcp.types`

**Gotchas:**
- `s.get('subscribers') or 0` / `s.get('created_utc') or 0` — Reddit returns `null` (not absent) for private/quarantine/u_-subs. `.get(key, default)` does NOT apply default when key exists with `None`; `or 0` handles both cases.

---

## API Endpoints

### OAuth (Bearer via `https://oauth.reddit.com`, cached token from `client.py`)

| CLI Command | HTTP Method | Endpoint | Module |
|---|---|---|---|
| search_subreddits | GET | `/subreddits/search` | search_subreddits.py |
| index_subreddits | GET | `/r/{sub}/search` (per sub) | index_subreddits.py |
| index_subreddits | GET | `/r/{sub}/comments/{id}` (per post) | index_subreddits.py |
