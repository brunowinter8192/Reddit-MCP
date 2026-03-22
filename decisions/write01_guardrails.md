# Write Guardrails

## Status Quo (IST)

Both `reply_to_post` and `reply_to_comment` enforce two server-side guardrails: (1) ALLOWED_SUBREDDITS allowlist — 27 subreddits hardcoded in each workflow file; submissions to any other subreddit return a BLOCKED message. (2) `confirm=False` dry-run mode — without `confirm=True`, the tool returns a DRY RUN preview showing subreddit, post/comment ID, and comment text, without posting. `delete_comment` has no allowlist check and no confirm guard — it executes immediately on any comment_id.

## Evidenz

No benchmarks run.

## Recommendation (SOLL)

Pending — needs evaluation.

## Offene Fragen

- ALLOWED_SUBREDDITS is duplicated between `reply_to_post.py` and `reply_to_comment.py` — should it be extracted to a shared constants module?
- Should `delete_comment` also require `confirm=True` to prevent accidental deletions?

## Quellen

None yet.
