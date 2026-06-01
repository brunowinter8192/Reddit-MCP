# Reddit CLI

Reddit API integration for searching, browsing, and interacting with Reddit. Implemented as a CLI tool (argparse, 14 subcommands) wrapping the `src/reddit/` workflow layer.

## Entry Point

- `cli.py` (226 LOC) — argparse dispatcher for 14 subcommands; imports workflow functions from `src.reddit.*`, prints `result[0].text`; configures logging to `src/logs/reddit_mcp.log`
- Wrapper: `~/.local/bin/reddit-cli` calls `cli.py`
- Legacy: workflow functions return `list[TextContent]` (mcp.types) for compatibility; `cli.py` extracts `result[0].text`

## Pipeline Components

### Read Authentication

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Read Auth** | User-Agent header only (no OAuth) | `REDDIT_USER_AGENT` env, default `MCP-Reddit/1.0 (Read-Only)` |

### Write Authentication

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Browser Session** | pydoll Chrome with persistent session | `~/.reddit-mcp/session/`, headless default, `REDDIT_HEADED` env to show UI |
| **OAuth Token** | token_v2 cookie extracted from browser session | Bearer token for `oauth.reddit.com` |

### Read Pipeline

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Post Search** | `www.reddit.com/search.json`, `*.json` public endpoints | MAX_LIMIT=100, limit floor=10 |
| **Comment Tree** | `www.reddit.com/r/{sub}/comments/{id}.json` | depth=5, MIN_SCORE=3, MAX_LIMIT=500, limit floor=25 |
| **User Data** | `/user/{name}/submitted.json`, `/user/{name}/comments.json` | MAX_LIMIT=100 |
| **Inbox** | `oauth.reddit.com/message/{where}` (authenticated) | MAX_LIMIT=100, limit floor=10 |

### Write Pipeline

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Write Guardrails** | ALLOWED_SUBREDDITS allowlist + confirm=False dry-run | 27 subreddits hardcoded in `reply_to_post.py`, `reply_to_comment.py` |
| **Write Operations** | `oauth.reddit.com/api/comment`, `oauth.reddit.com/api/del` | POST via requests with Bearer token |

### Formatting

| Component | Implementation | Config |
|-----------|---------------|--------|
| **Output Formatting** | `formatting.py` — post/comment/message text formatting | selftext≤300 chars, comment body≤500 chars, message body≤300 chars |
| **Deduplication** | Title+author key dedup, keep highest-scoring post per group | Applied in `format_posts()` |

### Delivery

| Component | Implementation | Config |
|-----------|---------------|--------|
| **CLI** | argparse | 14 subcommands via `cli.py`, wrapped by `~/.local/bin/reddit-cli` (see `cli.py` for full list) |

## Key Files

| File | Component |
|------|-----------|
| `cli.py` | Delivery (argparse entry point, 14 subcommands) |
| `src/reddit/auth.py` | Read Authentication |
| `src/reddit/browser.py` | Browser Session |
| `src/reddit/client.py` | OAuth Token, shared API constants |
| `src/reddit/formatting.py` | Output Formatting, Deduplication |
| `src/reddit/search_posts.py` | Post Search |
| `src/reddit/get_post_comments.py` | Comment Tree |
| `src/reddit/reply_to_post.py` | Write Guardrails, Write Operations |
| `src/reddit/reply_to_comment.py` | Write Guardrails, Write Operations |
| `src/reddit/delete_comment.py` | Write Operations |
| `src/reddit/get_inbox.py` | Inbox |

## Project Structure

```
Reddit/
├── cli.py                          → Entry point (argparse, 14 subcommands)
├── requirements.txt
├── README.md                       → Setup & external docs
├── Evaluation_Proposals/           → Session eval proposals
│   └── 2026-03-13_session-eval.md
├── decisions/                      → Pipeline decision records
│   ├── auth01_read_auth.md
│   ├── auth02_browser_session.md
│   ├── auth03_oauth_token.md
│   ├── retrieval01_post_search.md
│   ├── retrieval02_comment_tree.md
│   ├── retrieval03_user_data.md
│   ├── retrieval04_inbox.md
│   ├── write01_guardrails.md
│   ├── write02_write_operations.md
│   ├── formatting01_output.md
│   └── delivery01_mcp_tools.md
├── skills/                         → Plugin skill definitions (Claude Code convention)
│   └── reddit-search/
├── src/
│   └── reddit/                     → [DOCS.md](src/reddit/DOCS.md)
└── dev/                            → Dev research
    └── formatting/
        └── 01_crosspost_research.md
```

## Documentation Tree

- [src/DOCS.md](src/DOCS.md) — `src/` package hub → reddit domain

## Dev Research

- `dev/formatting/01_crosspost_research.md` — crosspost deduplication research: real-world examples of same post across subreddits, dedup signals (exact title, same author), and rationale for client-side title+author dedup in `format_posts()` over Reddit's `/duplicates/` endpoint
