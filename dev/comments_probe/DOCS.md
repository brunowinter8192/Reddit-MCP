# dev/comments_probe/

## Problem

Three empirical questions about the Reddit comments API, to inform a comment-indexing design:

1. **Call pattern** — Is one `GET /r/{sub}/comments/{post_id}.json` call sufficient, or does the response contain `kind:"more"` stubs requiring additional `/api/morechildren` expansion calls?
2. **Comment volume per post** — How many comments are fetched in the initial call vs hidden behind more-stubs vs reported by the post's `num_comments` field? Distribution across 35 test posts.
3. **Structural representation** — How is threading represented in the JSON? What fields are available per comment? What signals depth/parent relationship?

Production code status quo: comment fetching now lives in `index_subreddits.py` (`fetch_post_comments_md()` -> `walk_comments()`), which skips `kind:"more"` stubs (`if item.get("kind") != "t1": continue`). No expansion calls are made in production. The original `get_post_comments.py` tool was removed in the 14->2 reduction. See `decisions/retrieval02_comment_tree.md`.

## Investigation

### Code Analysis

`get_post_comments.py` (then-production comments tool, since removed in the 14->2 reduction — comment logic now in `index_subreddits.py`) read directly during this investigation:

- URL: `{API_BASE}/r/{subreddit}/comments/{post_id}.json` where `API_BASE = "https://www.reddit.com"` (from `src/reddit/client.py`)
- Then-production params (of the removed tool): `DEPTH=5`, `MIN_SCORE=3`, limit floor=25, `COMMENTS_MAX_LIMIT=500`
- Response shape: `raw_data[0]` = post listing, `raw_data[1]` = comments listing at `["data"]["children"]`
- `kind == "t1"` → real comment; `data.replies` is a dict if has replies, `""` if leaf
- `kind == "more"` → MoreComments stub — production skips entirely, stubs are invisible to callers

Probe uses `limit=500, depth=10` to maximise initial-call coverage (exploration-mode, not production-realistic).

### External Research

| Source | Result | Relevance |
|---|---|---|
| `Reddit_reference: Endpoints.md` — `/api/morechildren` | Max 100 children per call; serial-only ("you may only make one request at a time to this API endpoint") | Bounds expansion strategy: N hidden IDs require ⌈N/100⌉ sequential calls minimum |
| `Reddit_reference: Endpoints.md` — `/comments/{article}` | `depth`, `limit`, `sort` params documented; response is a two-element JSON array | Confirms `raw_data[0]`/`raw_data[1]` split and available query params |

### Hypotheses

| Hypothesis | Status | Evidence |
|---|---|---|
| One `/comments/{id}.json` call fetches all comments | **Partially confirmed** — with `limit=500, depth=10` | 29/35 posts ≥95% coverage; 6/35 posts contain more-stubs (17.1%). Min coverage 50%, median 97.7%. More-stubs carry very small hidden_est (total 5 across 6 stubs), suggesting near-complete retrieval even at production `depth=5, limit=500`. |
| Posts with high `num_comments` produce >0 more-stubs | **Active** — not strictly confirmed | Stubs observed on posts with `num_comments` 42–442; but most high-count posts (including 432-comment `1srtzk4`) have 0 stubs. Stub appearance depends on thread topology, not just total count. |
| Comment depth follows long-tail distribution (most comments shallow) | **Confirmed** | 71.6% of all 3329 comments sit at depth 0–1; max depth 9 seen on multiple posts. Distribution is strongly shallow. |
| Single-call top-10-by-score is stable (no high-score comment hidden in stubs) | **Confirmed** — `r/ClaudeAI/1q3t579`, 2026-05-29 | All 10 true top-10 comments present in the initial call. Global highest-scored stub-hidden comment: rank #31, score 3 vs rank-10 cutoff score 17 → safety margin 14 points. Full tree required only 1 extra morechildren call (3 hidden comments, none near top-10). See `02_single_call_topn_stability_reports/2026-05-29_1q3t579.md`. |

## Scripts

### 01_fetch_inspect.py

Empirical probe: fetches comment trees for 35 claude-sub posts, walks trees for t1/more stats, expands one more-stub via `/api/morechildren`, dumps structural field example, writes report MD.

```bash
# Run from project root
/path/to/.venv/bin/python3 dev/comments_probe/01_fetch_inspect.py > /tmp/comments_probe_run.md 2>&1
```

Output: `dev/comments_probe/01_fetch_inspect_reports/<date>_claude_subs.md` (e.g. `2026-05-28_claude_subs.md`)

### 02_single_call_topn_stability.py

Top-N stability probe on a single high-comment-count post (`r/ClaudeAI/1q3t579`, 442 comments).
Measures whether one API call captures the genuine top-10-by-score comments, or whether
`more`-stubs can hide a high-score comment. Uses OAuth Bearer auth (headed Chrome required —
see `decisions/OldThemes/reddit_oauth_headed_auth/`).

Three steps: (1) single call with `sort=top, limit=1000`, (2) recursive morechildren expansion
of all stubs until 0 remain, (3) sort complete set by score → true top 10 with initial/loaded
labels + global safety margin of highest-scored loaded comment vs rank-10 cutoff.

```bash
# Run from project root — requires headed Chrome (REDDIT_HEADED=1 set inside script)
.venv/bin/python3 dev/comments_probe/02_single_call_topn_stability.py > /tmp/02_probe.txt 2>&1
```

Output: `dev/comments_probe/02_single_call_topn_stability_reports/2026-05-29_1q3t579.md`
