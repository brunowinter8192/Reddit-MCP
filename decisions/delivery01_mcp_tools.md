# MCP Tools

## Status Quo (IST)

`server.py` exposes 14 tools via FastMCP (`FastMCP("Reddit")`). Tool docstrings are one-sentence lean descriptions (detailed parameter docs live in SKILL.md). All sync tools return `list[TextContent]`. Write tools are `async` (require browser session). Tool parameters use `Literal` types for enum-like choices. Default limits are 25 for most listing tools, 50 for `get_post_comments`. The server is started via `mcp-start.sh` which manages venv setup and dependency sync via `.venv/.requirements.sha` diff.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Should pagination be added for tools that cap at MAX_LIMIT (e.g., `after` cursor parameter)?
- Is 14 tools the right granularity, or should some listing tools be consolidated with a `feed_type` parameter?

## Quellen

None yet.
