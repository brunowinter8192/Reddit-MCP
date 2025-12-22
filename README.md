# Reddit MCP Server

MCP server for searching Reddit posts and retrieving comments (read-only).

## Prerequisites

- Python 3.11+

## Setup

1. Create virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Register with Claude Code:
```bash
claude mcp add-json reddit "$(cat .mcp.json | jq '.mcpServers.reddit')"
```

## Tools

**search_posts** - Search posts across all of Reddit

**search_subreddit** - Search posts within a specific subreddit

**get_post_comments** - Get a post with its comment tree

## Environment Variables

| Variable | Description |
|----------|-------------|
| REDDIT_USER_AGENT | Custom user agent string (optional) |

## Rate Limits

Read-only API has lower rate limits (~10 requests/minute). For heavy usage, consider applying for official API access at https://www.reddit.com/wiki/api
