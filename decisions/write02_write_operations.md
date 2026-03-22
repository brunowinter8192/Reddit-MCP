# Write Operations

## Status Quo (IST)

Comments are posted via `POST oauth.reddit.com/api/comment` with `thing_id=t3_{post_id}` (post reply) or `thing_id=t1_{comment_id}` (comment reply). Deletion uses `POST oauth.reddit.com/api/del` with `id=t1_{comment_id}`. All write calls use `requests.post` with Bearer token headers. The token is fetched from the browser session on each call (no caching). `api_type=json` is set for comment submission; the response is checked for `errors` field before extracting the created comment data.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Are there rate limits on the OAuth `/api/comment` endpoint that should be handled with backoff?
- Should the write operations validate text length before submission (Reddit has a 10,000 char limit)?

## Quellen

None yet.
