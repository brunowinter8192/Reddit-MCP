# Comments Integration — Probe Findings + MD Design (2026-05-28)

## Context

After completing the `index_subreddits` production migration (Reddit-6l2, same session), comments indexing is the next pipeline step. Rather than evaluating empirically, after the first probe run a pragmatic decision was made: implement a gut pick, iterate once real production data exists.

## Probe — `dev/comments_probe/01_fetch_inspect.py`

### Setup

| Item | Value |
|---|---|
| Test set | 35 posts (all from `reddit_posts` collection after run 3) |
| Subs | ClaudeAI 9, ClaudeCode 9, Anthropic 9, claude 8 |
| Endpoint | `GET /r/{sub}/comments/{post_id}.json` |
| Params | `sort=confidence, limit=500, depth=10, raw_json=1` |
| Sleep | 1s between calls |
| Plus | 1 additional `/api/morechildren` call for stub expansion |
| Report | `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md` |

### Findings

**Stubs are factually irrelevant.** In 29/35 posts (83%) ZERO `kind:"more"` stubs occurred — one call delivered everything. In 6/35 (17%) there was 1 stub each. Total hidden estimate across all 35 posts: **5 comments** = 0.15% of the total comment mass of 3329 fetched.

**Depth distribution strongly shallow.** 71.6% of all comments at depth 0-1. Max depth across all posts: 9 (deep nesting exists but is rare and long-tail).

**Coverage range** (t1_total / num_comments_api): min 50.0% (smallest post with 1/2 comments — structural noise on mini-posts), max 103.0% (more comments returned than `num_comments` reported — Reddit count inconsistency), median 97.7%.

**morechildren expansion fully in one call.** Test against a stub from `r/ClaudeAI/1q3t579`: 3 child IDs sent, 3 comments returned, 0 nested stubs. A single call suffices for the typical long-tail expansion.

**Comment fields sufficient for MD indexing.** Available per `t1`: `id, author, score, body, created_utc, depth, parent_id, link_id, permalink, controversiality, gilded, distinguished, stickied, is_submitter`. Sufficient for rich MD rendering without supplementary calls.

**Production-code side finding.** `src/reddit/get_post_comments.py:130` silently skips `more`-stubs (`if comment.get("kind") != "t1": continue`). The current direct CLI thus potentially loses long-tail comments — which is fine for this tool's UX (top-N readable comments), but must be made explicit as a pattern for RAG indexing.

## Pragmatic Pivot

Probe data shows: stubs are rare enough and contain few enough comments that the whole morechildren-expansion architecture would be unnecessary. Instead of further empiricism, a direct pick was made:

- `sort=top` instead of `confidence` (top comments first — stubs irrelevant)
- `limit=100, depth=3` (instead of 500/10 — production-realistic)
- **Top 10 by score, depth-agnostic** (depth 0-2 collectible, top 10 score-sorted)
- NO morechildren call in production
- Iterate once real data shows it's insufficient

User wording: "we pick this by gut feel and iterate further once we have data"

## MD-Format Iteration

Three sample MDs generated for eyeball iteration over the same post (`r/ClaudeAI/1tbwwel`, 109 comments, depth 0-5):

### v1 — Flat Top 10 by Score

Header with full post metadata (sub, author, score, comments-count, permalink, URL, created). Comments as a numbered list 1-10 strictly by score, depth as annotation (`### N. u/X (score Y, depth Z, reply to u/W)`).

**Problem:** reply chain not visible. If #6 is a depth-0 and #9 is the reply to it, #7 and #8 (other depth-0 comments) sit between them — tree context is lost.

### v2 — Top 5 Top-Level Threads + All Replies

Top 5 threads by top-level score, each fully rendered with all its depth 0-2 descendants. Heading levels mark depth (`### depth 0`, `#### ↳ depth 1`, `##### ↳↳ depth 2`).

**Problem:** deviates from the user spec ("top 10 by score, depth-agnostic"). User wanted a strict top 10, not 5 top-level threads with many replies.

### v3 — Top 10 by Score, Tree-Grouped (Final)

Pick top 10 by score depth-agnostically. For each depth-0 pick: render directly under it all picked depth-1/2 whose parent (via `parent_id`) is also in the top 10. Orphans (picked d1/d2 whose parent is NOT in top 10) go at the end in a separate `## Standalone replies` section.

**Plus drastic metadata reduction:** only `# Title` as header, no `**Post ID:**`, no sub, no author, no score, no permalink, no URL. Subreddit and post_id live in the filename (`{sub}__{post_id}.md`). Title stays as a semantic summary signal intentionally present in embedding space.

**Rationale for metadata reduction:** the RAG chunker (`src/rag/chunker.py`) does recursive character split without markdown awareness, without frontmatter detection, without HTML-comment stripping. Metadata cannot live "in the MD but not in the index" — everything ends up in the embedding. Dedup code reads post_id from the filename anyway, title-hash from the `# Title` line. All other fields are pure embedding noise.

## Final Architecture (v3)

### MD Structure

```markdown
# {title}

---

{selftext}

---

## Top Comments (10 score-sorted, tree-grouped)

### u/alice (score 102)
First top-level comment body

#### ↳ u/bob (score 87)
Reply to alice

##### ↳↳ u/carol (score 45)
Reply to bob

### u/dave (score 89)
Second top-level comment

---

## Standalone replies (parent not in top 10)

### u/eve (score 30, depth 1)
Orphan reply body
```

### Pipeline Extension in `index_subreddits.py`

Position: AFTER `dedup_f4a()`, BEFORE `write_new_posts()`. Per net-new post:

1. `GET /r/{sub}/comments/{post_id}.json?sort=top&limit=100&depth=3&raw_json=1`
2. Tree-walk, collect all t1 at depth 0-2 with (id, parent_id, depth, score, author, body)
3. Select top 10 by score
4. Grouping: depth-0 picks as top-level threads, depth-1/2 picks whose `parent_id` is in the picked-set nest under the parent (recursive), depth-1/2 picks whose parent is NOT in the picked-set become orphans
5. Within each group: sorted by score
6. Render with heading levels + `↳`/`↳↳` markers, plus an orphan section at the end if present
7. 1s sleep between comments calls (politeness)

### Sort Algorithm

```python
top10 = sorted(all_d0_d1_d2, key=score, desc)[:10]
top10_ids = {c.id for c in top10}

depth0_picks = [c for c in top10 if c.depth == 0]
depth0_picks.sort(key=score, desc)

orphans = []
children_of = {}  # parent_id -> [child]

for c in top10:
    if c.depth == 0:
        continue
    if c.parent_id in top10_ids:
        children_of[c.parent_id].append(c)
    else:
        orphans.append(c)

# Render: for each d0 → recurse on picked children (by score within level)
# Then: orphans by score
```

### Pre-Decisions No Longer Negotiable

- `sort=top` (production), `limit=100`, `depth=3`
- Top 10 by score, depth-agnostic (depth 0-2)
- Comment body NOT truncated (analogous to selftext)
- Heading level signals depth visually
- Metadata reduction: only title in MD body, rest in filename
- NO `/api/morechildren` call in production (probe showed: irrelevant)
- NO content-hash comment dedup (open question, deferred)

## Pre-Migration Cleanup Decision

The existing `reddit_posts` collection (35 MDs from dev test runs) is indexed with the old metadata format and without comments. Before the first production test of the new pipeline: **wipe** instead of mixed state.

```bash
rag-cli delete --collection reddit_posts
rm /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG/data/documents/reddit_posts/*.md
```

These are test artifacts with no production value, a clean restart is more consistent than retroactive backfill logic.

## Latency Estimate Production

Based on the `index_subreddits` baseline (76s indexing for 17 posts / 69 chunks, 02-probe):

| Stage | Estimate |
|---|---|
| Stage 1 Posts-Fetch (4 subs × 5) | ~6s |
| Stage 2 Comments-Fetch (17 posts × 1.5s = 1s sleep + 0.5s call) | ~25s |
| Stage 3 MD-Write (larger MDs with comments) | <1s |
| Stage 4 Indexing (~100-150 chunks instead of 69) | ~110-165s |
| Stage 5 Search-Smoke | ~4s |
| **Total Wallclock** | **~145-200s** |

Stays clearly within the bg-mode acceptance range (hook `rewrite_reddit_index_background` applies).

## Source Inventory This Session

- `dev/comments_probe/01_fetch_inspect.py` (491 LOC, one-shot probe for the 35-post empirics)
- `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md` (probe report)
- `dev/comments_probe/DOCS.md` (investigation-module format)
- Sample MDs exclusively in `/tmp/` (not committed, served only the iteration eyeballing)

## Status After Session

Design is crystallized, production-worker scope is mentally ready (pipeline position, code patterns, live-test plan, decisions-update list), dispatch awaits the next session.

## Sources

- Reddit_reference collection: `Endpoints.md` for `/comments/{article}` and `/api/morechildren` semantics (max 100 children/call, serial-only)
- `src/reddit/get_post_comments.py` for the existing comment-tree-walk pattern (production tool, remains unchanged)
- `dev/meta_tool_probe/02_index_5_per_sub.py` for the fetch+MD-write+index template pattern
