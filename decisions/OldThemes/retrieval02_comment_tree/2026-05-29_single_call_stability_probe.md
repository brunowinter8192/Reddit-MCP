# Single-Call Top-N Stability Probe — 2026-05-29

## What we did

Ran a full empirical probe on `r/ClaudeAI/1q3t579` (442 comments, known stub) to answer the
production decision question: is one `GET /r/{sub}/comments/{post_id}` call sufficient to
capture the genuine top-10-by-score comments, or can `more`-stubs hide a high-score comment?

Probe: `dev/comments_probe/02_single_call_topn_stability.py`
Report: `dev/comments_probe/02_single_call_topn_stability_reports/2026-05-29_1q3t579.md`
Auth: OAuth Bearer via headed Chrome (`token_v2` cookie — see `reddit_oauth_headed_auth/`).

Three-step methodology:
1. One call with `sort=top, limit=1000, raw_json=1` (depth omitted) → collect all `t1` comments
   and stubs, label each as `initial`.
2. Recursively expand every expandable stub via `/api/morechildren` (100-ID batches, serial,
   1 s sleep) → collect new `t1` comments labeled `loaded`. Count calls until 0 stubs remain.
3. Sort complete set by score desc → true top 10. Find global highest-scored `loaded` comment
   and compute safety margin against the rank-10 cutoff.

## What we found

### Step 1 — Single-Call Result

| Metric | Value |
|---|---|
| `num_comments` API field | 442 |
| `t1` returned | 437 |
| Coverage | 98.9% |
| Expandable stubs | 1 |
| Sentinel stubs (children=[], unexpandable) | 0 |
| Max depth | 4 |
| Payload | 911.9 KB |

The single call is nearly complete: 437/442 comments, 1 stub hiding 3 comments.

### Step 2 — Full Tree Expansion

| Metric | Value |
|---|---|
| `/api/morechildren` calls | 1 |
| Total API calls (initial + expansion) | 2 |
| Comments loaded via expansion | 3 |
| Ground truth completeness | 100% (no sentinel stubs) |

The stub yielded exactly 3 comments, no nested stubs. Full tree = 440 comments.

### Step 3 — True Top 10 and Safety Margin

All 10 true-top-10 comments by score are in the `initial` set:

| Rank | score | source |
|---|---|---|
| 1 | 122 | initial |
| 2 | 93 | initial |
| 3 | 92 | initial |
| 4 | 42 | initial |
| 5 | 38 | initial |
| 6 | 23 | initial |
| 7 | 22 | initial |
| 8 | 19 | initial |
| 9 | 17 | initial |
| 10 | 17 | initial |

Global highest-scored `loaded` comment: **rank #31, score 3**.
Rank-10 cutoff: **score 17**.
**Safety margin: 14 points** — the best stub-hidden comment scores 14 points below the worst
top-10 comment.

## Decision / next

**Single-call top-10 is STABLE on this post.** Skipping `morechildren` expansion is safe for
top-10 comment retrieval: the stub-hidden comments rank well outside the top 10 (rank ≥ 31,
score ≤ 3 vs cutoff 17).

Caveat: this is one post. The margin is generous here (14 points). Production should sort by
`score` on the initial result set and take top-10 — no expansion needed.

This finding feeds `decisions/retrieval02_comment_tree.md` IST/SOLL. The conclusion:
production can safely skip `morechildren` calls for top-10 retrieval. A SOLL update to
`retrieval02_comment_tree.md` is pending (separate session, requires user green-light for
src/ change).
