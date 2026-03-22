# Reddit MCP — Root

Root-level modules for running the MCP server.

## Documentation Tree

- [src/DOCS.md](src/DOCS.md) — `src/` package: hub → reddit domain

## server.py

**Purpose:** FastMCP entry point. Registers all MCP tools and delegates each call to the corresponding workflow function in `src/reddit/`.
**Input:** MCP tool calls from Claude Code (parameters defined per tool via `@mcp.tool` decorators).
**Output:** MCP-compliant `list[TextContent]` responses for each registered tool.

## mcp-start.sh

**Purpose:** Server launcher. Bootstraps `.venv` if missing, auto-syncs pip dependencies when `requirements.txt` changes (compares against `.venv/.requirements.sha`), then starts the server via `fastmcp run`.
**Input:** None. Run from project root.
**Output:** Running MCP server process serving `server.py`.

**Usage:**
```bash
./mcp-start.sh
```
