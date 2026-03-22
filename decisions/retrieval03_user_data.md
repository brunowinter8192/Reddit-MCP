# User Data

## Status Quo (IST)

`get_user_posts` and `get_user_comments` use `www.reddit.com/user/{username}/submitted.json` and `/user/{username}/comments.json` respectively — public JSON endpoints, no authentication. Supports `sort_by` (hot/new/top/controversial) and `time_filter` (hour/day/week/month/year/all). MAX_LIMIT=100, limit floor=10. Output formatted via `format_posts()` and `format_comments()` respectively.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Should user data tools gracefully handle suspended or private accounts (currently will raise HTTP error)?
- Is the same dedup logic needed for user posts as for search results?

## Quellen

None yet.
