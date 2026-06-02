# CLI Tools

## Status Quo (IST)

`cli.py` exposes 2 subcommands: `search_subreddits` and `index_subreddits`. No `server.py` exists — this is a pure CLI tool wrapped by `~/.local/bin/reddit-cli`. Both subcommands are sync (no async at the CLI layer — OAuth token acquisition is async internally but surfaced via `get_read_headers()` which calls `asyncio.run()` as needed).

## Evidenz

14→2 tool reduction driven by: `www.reddit.com` IP-block (8 read tools dead), explicit user decision to remove write tools (4 tools), collapse to research pipe only.

## Recommendation (SOLL)

Keep — 2 tools is the correct scope for the drilldown research pipe. No pagination, no consolidation needed at current usage scale.

## Offene Fragen

None.

## Quellen

None.
