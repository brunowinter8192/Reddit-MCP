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
`cli.py` → `search_subreddits_workflow(query, …)` → `keyword_fallback()` → `fetch_subreddit_search()` → `get_read_headers()` (client.py, cached token) → `oauth.reddit.com/subreddits/search` → `format_subreddits()` → `str`

**index_subreddits:**
`cli.py` → `index_subreddits_workflow(query, subs, limit=5, sort_by="relevance", …)` → `get_read_headers()` (client.py, cached token) → `fetch_all_subs(…, limit=5, sort_by)` with per-sub `keyword_fallback()` (fetch_posts.py) → dedup → `fetch_all_comments()` (fetch_posts.py) → `write_new_posts()` → `run_index()` → `str`

**deep:**
`cli.py` → `index_subreddits_workflow(query, [subreddit], limit=50, sort_by="relevance", …)` → same pipeline as `index_subreddits` with `fetch_all_subs(…, limit=50, sort_by)` → `str`

## Modules

### browser.py (110 LOC)

**Purpose:** Manages a persistent pydoll Chrome session for Reddit login; handles login persistence and anti-detection configuration.
**Reads:** `REDDIT_HEADED` env var (headed window for manual login setup when set); session files in `~/.reddit-cli/session/`.
**Writes:** session data to `~/.reddit-cli/session/`.
**Called by:** `client.py`
**Calls out:** `pydoll`

---

### client.py (83 LOC)

**Purpose:** Shared constants, cached OAuth token, and query helpers. Provides `OAUTH_BASE`, `MAX_LIMIT` to workflow modules; provides `get_read_token()`, `get_read_headers()` (disk-cached Bearer, JWT exp check, 300s margin), `get_authenticated_tab()`, `get_token_v2()`, `build_auth_headers()`, `keyword_fallback()`.
**Reads:** `~/.reddit-cli/token_cache.json` (cached token); browser session via `browser.py` on cache miss.
**Writes:** `~/.reddit-cli/token_cache.json` on fresh mint.
**Called by:** `search_subreddits.py`, `index_subreddits.py`, `fetch_posts.py`
**Calls out:** none (stdlib only; browser.py is an internal dependency)

---

### fetch_posts.py (97 LOC)

**Purpose:** OAuth network I/O for post and comment fetching — fans out search across subreddits with keyword fallback, then fetches and renders comment trees per post.
**Reads:** `oauth.reddit.com/r/{sub}/search` (1 call/sub, 1s sleep between subs); `oauth.reddit.com/r/{sub}/comments/{id}` (sort=top limit=1000, 1 call/post, 1s sleep between posts).
**Writes:** nothing (returns data to caller).
**Called by:** `index_subreddits.py`
**Calls out:** `requests`

---

### index_subreddits.py (203 LOC)

**Purpose:** Pipeline orchestrator + collection-side logic — fans out fetch, dedups (cross-batch + intra-batch F4A), fetches comments, writes MDs, and optionally indexes into RAG. Backs both the `index_subreddits` and `deep` CLI subcommands.
**Reads:** existing `*.md` filenames + `# title` lines in `RAG/data/documents/reddit-cli-posts/` (dedup state via `read_existing_state()`).
**Writes:** new `*.md` files to `RAG/data/documents/reddit-cli-posts/`; invokes `rag-cli index` subprocess (unless `--skip-index`); logs `md_bytes` per post and batch write count to `src/logs/reddit-cli.log`.
**Called by:** `cli.py`
**Calls out:** `subprocess`, `pydoll` (via `client.py` on token cache miss)

---

### render_posts.py (111 LOC)

**Purpose:** Pure MD rendering, no I/O — formats post/comment metadata (date, score) and renders comments into the tree-grouped design-v3 MD format.
**Reads:** nothing.
**Writes:** nothing (returns strings).
**Called by:** `fetch_posts.py` (`render_comments_md`), `index_subreddits.py` (`build_markdown`, `format_date`)
**Calls out:** `text_cleaning.py` (`strip_reddit_chrome_links`)

---

### text_cleaning.py (30 LOC)

**Purpose:** Shared text-cleaning utilities. `strip_reddit_chrome_links()` strips reddit UI chrome from markdown: removes `[username](reddit.com/user/...)` profile links (zero-content anchors), removes `[Nd ago](reddit.com/r/.../comment/...)` timestamp links, and collapses `[real text](reddit.com/r/.../comment/...)` content-anchor comment-permalink links to anchor text only. External links and reddit post links are untouched.
**Reads:** nothing.
**Writes:** nothing (pure string transform).
**Called by:** `render_posts.py`
**Calls out:** none (stdlib `re` only)

---

### search_subreddits.py (55 LOC)

**Purpose:** Searches for subreddit communities by topic via `oauth.reddit.com/subreddits/search`. Uses `keyword_fallback()`: 3-keyword cap, drop-from-back retry on 0 results, empty-query guard. Output: one line per sub `r/<name> (<subscribers>)`.
**Reads:** `oauth.reddit.com/subreddits/search` (cached Bearer).
**Writes:** nothing (returns `str`).
**Called by:** `cli.py`
**Calls out:** `requests`

---

## State
- `~/.reddit-cli/token_cache.json` — owned by `client.py` (`get_read_token()`/`get_read_headers()`); read by both workflows on every call, rewritten on cache miss/expiry.
- `~/.reddit-cli/session/` — owned by `browser.py`; pydoll Chrome profile dir, persists Reddit login across mints.
- `RAG/data/documents/reddit-cli-posts/` — owned by `index_subreddits.py` (dedup reads via `read_existing_state()`, writes via `write_new_posts()`); external to this package once written (consumed by `rag-cli`).
