# src/reddit/

## Role

Reddit API integration layer. Provides 2 workflows called by `cli.py`: subreddit search and subreddit indexing. Both use `oauth.reddit.com` with a cached Bearer token (from `client.py`). `www.reddit.com` is IP-blocked; UA-only auth is dead. Touch this package to change OAuth logic, token caching, output formatting, or drilldown pipe behavior.

## Public Interface

`__init__.py` is empty — no explicit exports. Entry via direct imports in `cli.py`:
```python
from src.reddit.<module> import <workflow>
```

## Flow

**search_subreddits:**
`cli.py` → search workflow → keyword fallback → cached-token headers (client.py) → `oauth.reddit.com/subreddits/search` → formatting → `str`

**index_subreddits:**
`cli.py` → index workflow (limit 5) → cached-token headers (client.py) → per-sub post fetch with keyword fallback (fetch_posts.py) → dedup → comment fetch (fetch_posts.py) → write MDs → RAG index → `str`

**deep:**
`cli.py` → index workflow with a single sub (limit 50) → same pipeline as `index_subreddits` → `str`

## Modules

### browser.py (110 LOC)

**Purpose:** Manages a persistent pydoll Chrome session for Reddit login, including login persistence and anti-detection configuration.
**Reads:** `REDDIT_HEADED` env var (headed window for manual login setup when set); session files in `~/.reddit-cli/session/`.
**Writes:** session data to `~/.reddit-cli/session/`.
**Called by:** `client.py`
**Calls out:** `pydoll`

---

### client.py (78 LOC)

**Purpose:** Shared constants, disk-cached OAuth Bearer token with expiry check, and query helpers for the workflow modules.
**Reads:** `~/.reddit-cli/token_cache.json` (cached token); browser session via `browser.py` on cache miss.
**Writes:** `~/.reddit-cli/token_cache.json` on fresh mint.
**Called by:** `search_subreddits.py`, `index_subreddits.py`, `fetch_posts.py`
**Calls out:** none (stdlib only; browser.py is an internal dependency)

---

### fetch_posts.py (89 LOC)

**Purpose:** OAuth network I/O for posts and comments: searches across subreddits with keyword fallback, then fetches and renders comment trees per post.
**Reads:** `oauth.reddit.com/r/{sub}/search` (1 call/sub, 1s sleep between subs); `oauth.reddit.com/r/{sub}/comments/{id}` (sort=top limit=1000, 1 call/post, 1s sleep between posts).
**Writes:** nothing (returns data to caller).
**Called by:** `index_subreddits.py`
**Calls out:** `requests`

---

### index_subreddits.py (192 LOC)

**Purpose:** Pipeline orchestrator: fans out fetch, dedups, fetches comments, writes MDs, optionally indexes into RAG. Backs `index_subreddits` and `deep`.
**Reads:** existing `*.md` filenames + `# title` lines in `RAG/data/documents/reddit-cli-posts/` (dedup state).
**Writes:** new `*.md` files to `RAG/data/documents/reddit-cli-posts/`; invokes `rag-cli index` subprocess (unless `--skip-index`); logs `md_bytes` per post and batch write count to `src/logs/reddit-cli.log`.
**Called by:** `cli.py`
**Calls out:** `subprocess`, `pydoll` (via `client.py` on token cache miss)

---

### render_posts.py (102 LOC)

**Purpose:** Pure MD rendering, no I/O: formats post/comment metadata and renders comments into the tree-grouped MD format.
**Reads:** nothing.
**Writes:** nothing (returns strings).
**Called by:** `fetch_posts.py`, `index_subreddits.py`
**Calls out:** `text_cleaning.py`

---

### text_cleaning.py (30 LOC)

**Purpose:** Strips reddit UI chrome links (profile, timestamp, comment-permalink anchors) from markdown; external and post links are untouched.
**Reads:** nothing.
**Writes:** nothing (pure string transform).
**Called by:** `render_posts.py`
**Calls out:** none (stdlib `re` only)

---

### search_subreddits.py (62 LOC)

**Purpose:** Searches subreddit communities by topic via `oauth.reddit.com/subreddits/search` with keyword fallback; one output line per sub.
**Reads:** `oauth.reddit.com/subreddits/search` (cached Bearer).
**Writes:** nothing (returns `str`).
**Called by:** `cli.py`
**Calls out:** `requests`

---

## State
- `~/.reddit-cli/token_cache.json` — owned by `client.py` (token minting and header building); read by both workflows on every call, rewritten on cache miss/expiry.
- `~/.reddit-cli/session/` — owned by `browser.py`; pydoll Chrome profile dir, persists Reddit login across mints.
- `RAG/data/documents/reddit-cli-posts/` — owned by `index_subreddits.py` (dedup reads and MD writes); external to this package once written (consumed by `rag-cli`).
