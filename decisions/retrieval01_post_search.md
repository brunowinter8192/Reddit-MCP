# Post Search

## Status Quo (IST)

Post search and listing tools (`search_posts`, `search_subreddit`, `get_hot_posts`, `get_top_posts`, `get_new_posts`, `get_rising_posts`, `search_subreddits`) all use `requests.get` against `www.reddit.com` public JSON endpoints (`/search.json`, `/r/{sub}/hot.json`, etc.) with `raw_json=1`. Limit floor is enforced at 10 (agent cannot go below). MAX_LIMIT=100. `format_posts()` deduplicates results by (title.lower, author.lower) key — highest-scoring post per group is kept, cross-post subreddits listed in output. Selftext preview truncated at 300 chars.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Is title+author dedup the right key? Crossposts with different titles (edits) are not caught.
- Should the limit floor (10) be configurable, or is it a server-side guardrail by design?

## Quellen

None yet.
