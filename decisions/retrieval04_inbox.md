# Inbox

## Status Quo (IST)

`get_inbox_workflow` fetches messages from `oauth.reddit.com/message/{where}` (where = inbox/unread/sent) using Bearer token authentication (browser session required). MAX_LIMIT=100, limit floor=10. Output formatted via `format_messages()` — shows read/unread status, message type, sender, subject, body preview (300 chars), and context link if present.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- Why does inbox use OAuth (browser session) while user data tools use public endpoints? Could inbox be accessed without authentication for the logged-in user via an alternative endpoint?
- Should mark-as-read functionality be added alongside inbox retrieval?

## Quellen

None yet.
