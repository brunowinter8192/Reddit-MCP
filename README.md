# Reddit MCP Server

MCP server for searching, browsing, and commenting on Reddit content.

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
        reddit-commenting/
            examples/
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
| REDDIT_USER_AGENT | Custom user agent string for read-only API (optional) |
| REDDIT_HEADED | Set to any value to show browser window during login (optional) |

## Rate Limits

Read-only API has lower rate limits (~10 requests/minute). Write operations use OAuth via browser session (separate rate limits).
