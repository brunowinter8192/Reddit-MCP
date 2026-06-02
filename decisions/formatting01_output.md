# Output Formatting

## Status Quo (IST)

`formatting.py` provides `time_ago()` only — converts Unix timestamps to relative strings (m/h/d/mo/y ago). Used by `search_subreddits.py` `format_subreddits()` for subreddit creation dates.

`format_subreddits()` lives in `search_subreddits.py` (not in `formatting.py`): formats subreddit name, title, subscribers, creation date, type, and description preview (300 chars). None-guards on `subscribers` and `created_utc` (`or 0`) protect against Reddit returning `null` for private/quarantine/u_-subs.

`index_subreddits.py` has its own formatting (`build_markdown()`, `render_comments_md()`) — does not use `formatting.py`.

All removed tools' formatters (`format_posts()`, `format_comments()`, `format_messages()`, `dedup_posts()`) are deleted.

## Evidenz

None required — trimmed to match surviving code.

## Recommendation (SOLL)

Keep — `time_ago()` is the correct minimal shared utility. No further formatting changes needed.

## Offene Fragen

None.

## Quellen

None.
