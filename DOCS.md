# Reddit CLI

Reddit research pipe: `search_subreddits` (community discovery) + `index_subreddits` (post+comment indexing into RAG). Retrieval via `rag-cli search_hybrid` (RAG project). All reads use OAuth Bearer (cached, see `decisions/auth03_oauth_token.md`). `www.reddit.com` is IP-blocked.

## Entry Point

- `cli.py` (75 LOC) — argparse dispatcher for 3 subcommands (`search_subreddits`, `index_subreddits`, `deep`); configures logging to `src/logs/reddit-cli.log`
- Wrapper: `~/.local/bin/reddit-cli` calls `cli.py`
- Workflow functions return plain `str`; `cli.py` prints the string directly

## Pipeline Components

### Read Authentication

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Read Auth** | OAuth Bearer via `get_read_headers()` (disk-cached, JWT exp, 300s margin) | `~/.reddit-cli/token_cache.json`; Chrome mint on miss (24h TTL) |

### Browser Session (token mint only)

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Browser Session** | pydoll Chrome — token mint only (when token cache is missing or expired); headless by default | `~/.reddit-cli/session/`, `REDDIT_HEADED` env (read by `browser.py`; when set, forces a headed window for manual login — default is `--headless=new`) |

### Pipe

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Discovery** | `oauth.reddit.com/subreddits/search` (keyword_fallback, 3-kw cap) | limit floor=5, MAX_LIMIT=100 |
| **Post Search** | `oauth.reddit.com/r/{sub}/search` per sub (keyword_fallback, per-sub independent) | limit=5, sort=relevance, t=all |
| **Comments** | `oauth.reddit.com/r/{sub}/comments/{id}` per post (top-10 by score, tree-grouped MD) | sort=top, limit=1000 |
| **Formatting** | `format_subreddits()` in `search_subreddits.py`; `build_markdown()` + `render_comments_md()` in `render_posts.py` (no metadata/timestamps, design-v3) | subreddit description≤300 chars |
| **CLI** | argparse, 3 subcommands | wrapped by `~/.local/bin/reddit-cli` |

## Key Files

| File | Component |
|------|-----------|
| `cli.py` | Entry point (3 subcommands) |
| `src/reddit/browser.py` | Chrome session (token mint only) |
| `src/reddit/client.py` | Cached OAuth token, shared constants, keyword_fallback |
| `src/reddit/fetch_posts.py` | Post+comment network I/O |
| `src/reddit/index_subreddits.py` | Indexing orchestrator + dedup + collection |
| `src/reddit/render_posts.py` | MD rendering (pure, no I/O) |
| `src/reddit/text_cleaning.py` | Chrome-link strip (shared by render + corpus reclean) |
| `src/reddit/search_subreddits.py` | Discovery |

## Project Structure

```
Reddit/
├── cli.py                          → Entry point (argparse, 3 subcommands)
├── requirements.txt
├── README.md                       → Setup & external docs
├── decisions/                      → Pipeline decision records
│   ├── auth01_read_auth.md
│   ├── auth02_browser_session.md
│   ├── auth03_oauth_token.md
│   ├── discovery01_search_subreddits.md
│   ├── retrieval01_post_search.md
│   ├── retrieval02_comment_tree.md
│   └── delivery01_cli_tools.md
├── skills/                         → Plugin skill definitions (Claude Code convention)
│   └── reddit-search/
├── src/
│   └── reddit/                     → [DOCS.md](src/reddit/DOCS.md)
└── dev/                            → Dev research
```

## Documentation Tree

- [src/DOCS.md](src/DOCS.md) — `src/` package hub → reddit domain

## Dev Research

- `decisions/OldThemes/retrieval01_post_search/crosspost_research.md` — crosspost deduplication research: real-world examples of same post across subreddits, dedup signals (exact title, same author), and rationale for client-side title-hash dedup in `dedup_f4a()` (`index_subreddits.py`) over Reddit's `/duplicates/` endpoint
