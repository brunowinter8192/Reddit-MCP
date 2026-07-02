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
`cli.py` → `index_subreddits_workflow(query, subs, limit=5, …)` → `get_read_headers()` (client.py, cached token) → `fetch_all_subs(…, limit=5)` with per-sub `keyword_fallback()` (fetch_posts.py) → dedup → `fetch_all_comments()` (fetch_posts.py) → `write_new_posts()` → `run_index()` → `str`

**deep:**
`cli.py` → `index_subreddits_workflow(query, [subreddit], limit=50, …)` → same pipeline as `index_subreddits` with `fetch_all_subs(…, limit=50)` → `str`

## Modules

### browser.py (117 LOC)

**Purpose:** Manages a persistent pydoll Chrome session for Reddit login; handles login persistence and anti-detection configuration.
**Reads:** `REDDIT_HEADED` env var (headed window for manual login setup when set); session files in `~/.reddit-cli/session/`.
**Writes:** session data to `~/.reddit-cli/session/`.
**Called by:** `client.py`
**Calls out:** `pydoll`

**Gotcha — headless mode requires `--headless=new`, NOT `options.headless = True`:**
`options.headless = True` adds old `--headless` (no-JS shell) — Reddit detects it and never sets `token_v2`. `--headless=new` (Chrome ≥112) runs the full Blink+V8 engine: real JS, real cookies, no window. UA override (`STEALTH_UA`) is also required — `--headless=new` sends `HeadlessChrome` in UA string without it, which Reddit uses as secondary detection. When `REDDIT_HEADED` is set neither flag is added (manual login setup only).

---

### client.py (91 LOC)

**Purpose:** Shared constants, cached OAuth token, and query helpers. Provides `OAUTH_BASE`, `MAX_LIMIT` to workflow modules; provides `get_read_token()`, `get_read_headers()` (disk-cached Bearer, JWT exp check, 300s margin), `get_authenticated_tab()`, `get_token_v2()`, `build_auth_headers()`, `keyword_fallback()`.
**Reads:** `~/.reddit-cli/token_cache.json` (cached token); browser session via `browser.py` on cache miss.
**Writes:** `~/.reddit-cli/token_cache.json` on fresh mint.
**Called by:** `search_subreddits.py`, `index_subreddits.py`, `fetch_posts.py`
**Calls out:** none (stdlib only; browser.py is an internal dependency)

---

### fetch_posts.py (104 LOC)

**Purpose:** OAuth network I/O for post and comment fetching. `fetch_all_subs(query, subreddits, headers, limit=LIMIT)` fans out across subreddits with `keyword_fallback()`; passes `limit` to `fetch_sub_posts()`. `fetch_sub_posts(sub, query, headers, limit=LIMIT)` hits `oauth.reddit.com/r/{sub}/search` with caller-controlled `limit` (default 5). `fetch_all_comments()` + `fetch_post_comments_md()` fetch and render comment trees per post. `collect_comments()` + `walk_comments()` extract the flat `t1` list from the raw API response. Both `except` blocks narrow to `requests.exceptions.RequestException` — structural bugs (e.g. `KeyError` on changed response shape) fly; transport/HTTP/JSON-decode failures degrade gracefully (logged + return empty).
**Reads:** `oauth.reddit.com/r/{sub}/search` (1 call/sub, 1s sleep between subs); `oauth.reddit.com/r/{sub}/comments/{id}` (sort=top limit=1000, 1 call/post, 1s sleep between posts).
**Writes:** nothing (returns data to caller).
**Called by:** `index_subreddits.py`
**Calls out:** `requests`

**Gotchas:**
- `_fetch` closure in `fetch_all_subs()` uses `_sub=sub` default-arg to capture per-iteration sub value (avoids late-binding closure bug).

---

### index_subreddits.py (208 LOC)

**Purpose:** Pipeline orchestrator + collection-side logic. `index_subreddits_workflow(query, subreddits, skip_index=False, limit=5)` coordinates: fetch (via `fetch_posts.py`, passing `limit`) → cross-batch dedup (`read_existing_state()` + `filter_against_existing()`) → intra-batch F4A (`dedup_f4a()`) → comment fetch (via `fetch_posts.py`) → write MDs (`write_new_posts()`, renders via `render_posts.py`) → optional RAG index (`run_index()` + `get_collection_stats()`). Used by both `index_subreddits` (limit=5, 1+ subs) and `deep` (limit=50, 1 sub) CLI subcommands. `build_summary()` is a pure string builder; `run_index()` + `get_collection_stats()` are called in the orchestrator's non-skip branch and passed as arguments. Empty query guard returns error before token acquisition. `run_index()` raises `RuntimeError` on non-zero exit from `rag-cli index`; the workflow catches it and returns a "INDEXING BLOCKED" summary string (staged posts + retry command) instead of calling `build_summary()` — the busy case ("busy"/"locked"/"in use" in stderr) is named distinctly from a general failure.
**Reads:** existing `*.md` filenames + `# title` lines in `RAG/data/documents/reddit-cli-posts/` (dedup state via `read_existing_state()`).
**Writes:** new `*.md` files to `RAG/data/documents/reddit-cli-posts/`; invokes `rag-cli index` subprocess (unless `--skip-index`); logs `md_bytes` per post and batch write count to `src/logs/reddit-cli.log`.
**Called by:** `cli.py`
**Calls out:** `subprocess`, `pydoll` (via `client.py` on token cache miss)

---

### render_posts.py (79 LOC)

**Purpose:** Pure MD rendering, no I/O. `_is_noise()` (module-level predicate, extracted from `render_comments_md()`) drops AutoModerator, `[deleted]`/`[removed]` bodies, bot-disclaimer text. `render_comments_md()` filters the comment pool via `_is_noise()`, selects top-10 by score, then passes each body through `strip_reddit_chrome_links()` before rendering into depth-0 threads with nested replies (design-v3 tree-grouped format). Comment headings render as `### u/author` — score is used for selection but NOT rendered in the heading. `build_markdown()` assembles the final per-post MD: `# title` + optional selftext (also stripped) + comments block; no metadata lines.
**Reads:** nothing.
**Writes:** nothing (returns strings).
**Called by:** `fetch_posts.py` (`render_comments_md`), `index_subreddits.py` (`build_markdown`)
**Calls out:** `text_cleaning.py` (`strip_reddit_chrome_links`)

---

### text_cleaning.py (32 LOC)

**Purpose:** Shared text-cleaning utilities. `strip_reddit_chrome_links()` strips reddit UI chrome from markdown: removes `[username](reddit.com/user/...)` profile links (zero-content anchors), removes `[Nd ago](reddit.com/r/.../comment/...)` timestamp links, and collapses `[real text](reddit.com/r/.../comment/...)` content-anchor comment-permalink links to anchor text only. External links and reddit post links are untouched.
**Reads:** nothing.
**Writes:** nothing (pure string transform).
**Called by:** `render_posts.py`
**Calls out:** none (stdlib `re` only)

---

### search_subreddits.py (58 LOC)

**Purpose:** Searches for subreddit communities by topic via `oauth.reddit.com/subreddits/search`. Uses `keyword_fallback()`: 3-keyword cap, drop-from-back retry on 0 results, empty-query guard. Output: one line per sub `r/<name> (<subscribers>)`.
**Reads:** `oauth.reddit.com/subreddits/search` (cached Bearer).
**Writes:** nothing (returns `str`).
**Called by:** `cli.py`
**Calls out:** `requests`

**Gotchas:**
- `s.get('subscribers') or 0` — Reddit returns `null` for private/quarantine/u_-subs; `or 0` handles key-present-but-None case that `.get(key, default)` misses.

---

## API Endpoints

### OAuth (Bearer via `https://oauth.reddit.com`, cached token from `client.py`)

| CLI Command | HTTP Method | Endpoint | Module |
|---|---|---|---|
| search_subreddits | GET | `/subreddits/search` | search_subreddits.py |
| index_subreddits | GET | `/r/{sub}/search` (per sub, limit=5) | fetch_posts.py |
| index_subreddits | GET | `/r/{sub}/comments/{id}` (per post) | fetch_posts.py |
| deep | GET | `/r/{sub}/search` (1 sub, limit=50) | fetch_posts.py |
| deep | GET | `/r/{sub}/comments/{id}` (per post) | fetch_posts.py |
