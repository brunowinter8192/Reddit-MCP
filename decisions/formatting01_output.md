# Output Formatting

## Status Quo (IST)

`formatting.py` provides three formatters: `format_posts()` (post listings), `format_comments()` (user comment listings), `format_messages()` (inbox). Timestamps are formatted as relative strings via `time_ago()` (m/h/d/mo/y ago). Post selftext previewed at 300 chars. Comment body previewed at 300 chars in `format_comments()` and 500 chars in `get_post_comments.py` (full body in focus mode). Message body previewed at 300 chars. `dedup_posts()` groups by (title.lower, author.lower) — keeps highest-scoring post, appends alternative subreddit names as "(also in: r/X)". All output is plain text, newline-separated.

## Evidenz

Crosspost dedup research with real examples (same-author multi-sub posts): `dev/formatting/01_crosspost_research.md`. Decision: client-side title+author dedup in `format_posts()` over Reddit `/duplicates/` API (covers self-posts, no N+1 calls).

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Are the truncation lengths (300/500 chars) sufficient for agent consumption, or do they lose important context?
- Should output include a machine-parseable format option (e.g., JSON) for tool chaining?

## Quellen

None yet.
