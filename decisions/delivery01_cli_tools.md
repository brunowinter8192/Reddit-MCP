# CLI Tools

## Status Quo (IST)

`cli.py` exposes 3 subcommands: `search_subreddits`, `index_subreddits`, and `deep`. No `server.py` exists — this is a pure CLI tool wrapped by `~/.local/bin/reddit-cli`. All subcommands are sync (no async at the CLI layer — OAuth token acquisition is async internally but surfaced via `get_read_headers()` which calls `asyncio.run()` as needed).

`deep` is a single-subreddit deep-dive: one positional `subreddit` arg (not a list), dispatches `index_subreddits_workflow([subreddit], limit=50)`. Same pipeline as `index_subreddits` — dedup, comment fetch, MD write, optional RAG index. `--skip-index` flag available for parity.

## Evidenz

14→2 tool reduction driven by: `www.reddit.com` IP-block (8 read tools dead), explicit user decision to remove write tools (4 tools), collapse to research pipe only.

## Recommendation (SOLL)

Keep — 2 tools is the correct scope for the drilldown research pipe. No pagination, no consolidation needed at current usage scale.

## Offene Fragen

None.

## Quellen

None.
