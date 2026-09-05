# The `--limit` flag on `search_subreddits`: what it does, and why it is in question, 2026-09-05

## What the flag does

`cli.py` exposes `--limit` on `search_subreddits` with default 25. `search_subreddits_workflow`
raises it to at least 5 and caps it at `MAX_LIMIT` = 100 (`src/reddit/client.py`), then passes
it straight to the subreddit-search endpoint as the result count. So the flag only changes how
many subreddits come back: fewer than 25 with a smaller value, up to 100 with a larger one.

## Why it is in question

The discovery step of the reddit-cli-search skill picks 3 to 5 subreddits from the FULL result
list. A `--limit` below 25 cuts candidates before that choice; a `--limit` above 25 is the only
way to see more than the default. monitor-cc's `block_search_subreddits_limit` hook blocks the
flag in both directions, because it checks only that the flag is present.

Observed use, from monitor-cc's `src/logs/hook_firing.jsonl` between 2026-08-29 and 2026-09-05
(the log's whole retention window): one block, `--limit 15` on two chained
`search_subreddits` calls on 2026-08-30. The same day's discovery call without the flag
returned 25 communities for "claude code", from which five were picked.

## Open decision

Either the flag has a purpose the hook should allow (raising the count above 25 is the only
candidate seen), or the flag leaves `cli.py` and the hook leaves monitor-cc with it. Not
decided here.
