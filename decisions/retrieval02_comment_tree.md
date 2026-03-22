# Comment Tree

## Status Quo (IST)

`get_post_comments_workflow` fetches post + comment tree from `www.reddit.com/r/{sub}/comments/{id}.json`. Comments are flattened recursively up to `DEPTH=5`. `MIN_SCORE=3` is hardcoded (not exposed as tool parameter). MAX_LIMIT=500, limit floor=25. Spam filtering is opt-in via `filter_spam` parameter — filters AutoModerator, [deleted], bot-suffixed authors, and distinguished comments. Comment body truncated at 500 chars in standard mode; no truncation in focus mode (`comment_id` specified). Focus mode also supports `context` parameter (up to 8 levels) for viewing a specific comment in context.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Is MIN_SCORE=3 the right threshold? Should it be lower for niche subreddits where scores are generally low?
- Is DEPTH=5 sufficient for most threads, or does it miss important nested discussions?

## Quellen

None yet.
