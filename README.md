# Reddit MCP Server

MCP server for searching, browsing, and analyzing Reddit content (read-only).

## Directory Structure

```
Reddit/
    server.py
    mcp-start.sh
    README.md
    CLAUDE.md
    requirements.txt
    .mcp.json
    API/
        Endpoints.md
    src/reddit/                          [See DOCS.md](src/reddit/DOCS.md)
    .claude-plugin/
        plugin.json
        marketplace.json
    skills/                              (plugin distribution, synced via pre-commit hook)
        reddit/
        agent-reddit-search/
    agents/                              (plugin distribution, synced via pre-commit hook)
        reddit-search.md
```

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

## Environment Variables

| Variable | Description |
|----------|-------------|
| REDDIT_USER_AGENT | Custom user agent string (optional) |

## Rate Limits

Read-only API has lower rate limits (~10 requests/minute). For heavy usage, consider applying for official API access at https://www.reddit.com/wiki/api
