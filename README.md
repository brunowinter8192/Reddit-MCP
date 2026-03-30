# Reddit MCP

Reddit plugin for Claude Code — search posts, browse comment trees, and reply to threads.

## Features

- **Multi-Source Search** — search all of Reddit or within a specific subreddit, with sort and time filters
- **Comment Tree Browsing** — fetch full comment threads with score filtering and depth control
- **Community Discovery** — find subreddits by topic
- **User Profiling** — browse any user's post and comment history
- **Feed Monitoring** — hot, top, new, and rising posts per subreddit
- **Reddit Commenting** — reply to posts and comments with subreddit allowlist safety
- **Inbox Access** — read and monitor Reddit messages and notifications
- **Autonomous Research Agent** — deep Reddit research across multiple queries without manual tool calls

## Quick Start

```
/plugin marketplace add brunowinter8192/claude-plugins
/plugin install reddit
# Restart session

# Search Reddit:
# Just ask Claude — the reddit-search agent handles it automatically
"What does Reddit say about Cursor AI?"
```

## Prerequisites

- Python 3.10+
- Chrome or Chromium (for write operations only — commenting, inbox)

Read-only tools (search, browse) work without Chrome.

## Setup

1. Create virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Register with Claude Code:
```bash
claude mcp add-json reddit "$(cat .mcp.json | jq '.mcpServers.reddit')"
```

3. (Optional) Configure environment variables in `.env`:

| Variable | Description |
|----------|-------------|
| `REDDIT_USER_AGENT` | Custom User-Agent for read-only API requests |
| `REDDIT_HEADED` | Set to any value to show browser window during write auth |

Write operations (commenting) require a one-time browser login on first use. The session is saved to `~/.reddit-mcp/session/` and reused on subsequent calls.

## Usage

### MCP Tools

| Tool | What it does | When to use |
|------|-------------|-------------|
| `search_posts` | Search all of Reddit for posts matching a query | General topic research across Reddit |
| `search_subreddit` | Search posts within a specific subreddit | Topic research in a known community |
| `get_post_comments` | Fetch a post and its full comment tree | Read community discussion on a specific post |
| `get_hot_posts` | Trending posts in a subreddit right now | See what's getting attention today |
| `get_top_posts` | Highest-scored posts in a subreddit | Find the most valued content over a time period |
| `get_new_posts` | Most recent posts in a subreddit | Monitor a community for fresh content |
| `get_rising_posts` | Posts gaining traction in a subreddit | Catch emerging discussions early |
| `search_subreddits` | Find subreddit communities by topic | Discover where a topic is discussed |
| `get_user_posts` | Posts submitted by a Reddit user | Research a specific user's contributions |
| `get_user_comments` | Comments written by a Reddit user | Research a user's opinions and activity |
| `reply_to_post` | Post a comment on a Reddit thread | Engage with a thread (requires write auth) |
| `reply_to_comment` | Reply to a specific comment | Continue a conversation thread (requires write auth) |
| `delete_comment` | Delete one of your own comments | Remove a posted comment (requires write auth) |
| `get_inbox` | Read Reddit inbox, unread messages, or sent items | Monitor replies and notifications (requires write auth) |

### Skills & Commands

- `/reddit:reddit-research` — Commenting workflow with tone calibration. Use when preparing or reviewing Reddit comments.

### Agents

- **reddit-search** — Autonomous Reddit research specialist. Runs multi-query searches, browses comment trees, and synthesizes findings. Dispatched automatically by the research skill.

## Workflows

### Read-Only Research

Search and browse without any authentication setup. Claude calls `search_posts`, `get_post_comments`, and related tools directly. The reddit-search agent handles multi-query research autonomously.

### Write Operations (Commenting)

First write operation triggers a browser login flow via pydoll Chrome. Complete the Reddit login once — the session is saved and reused. All write tools (`reply_to_post`, `reply_to_comment`, `delete_comment`, `get_inbox`) use this session.

Write operations include a dry-run mode (`confirm=False`) and are restricted to a hardcoded subreddit allowlist. No comment is posted until `confirm=True` is passed.

## Troubleshooting

<details>
<summary>Browser session expired — write operations fail</summary>

The pydoll Chrome session saved in `~/.reddit-mcp/session/` has expired. Delete the session folder and trigger any write operation to re-authenticate:

```bash
rm -rf ~/.reddit-mcp/session/
```

Then retry the write operation — a browser window will open for login.
</details>

<details>
<summary>Chrome or Chromium not found</summary>

Write operations require Chrome or Chromium to be installed. Install it:

- macOS: `brew install --cask google-chrome`
- Ubuntu: `sudo apt install chromium-browser`

Set `REDDIT_HEADED=1` in your `.env` to see the browser window during auth.
</details>

<details>
<summary>Read-only API rate limiting</summary>

The public Reddit API allows roughly 10 requests per minute without OAuth. If you hit rate limits, reduce the frequency of tool calls or add `REDDIT_USER_AGENT` in `.env` with a descriptive string to identify your client.
</details>

<details>
<summary>Comment not posting — subreddit not in allowlist</summary>

Write operations are restricted to a hardcoded subreddit allowlist. If the target subreddit is not allowed, the tool returns a dry-run result without posting. Check `src/reddit/reply_to_post.py` for the current allowlist.
</details>

## License

MIT
