
# Post/Comment Score Rendering — Closing the Selection-vs-Rendering Gap (2026-08-03)

## Context

Score already drove selection (top-10-by-score in `render_comments_md`, highest-score-wins in `dedup_f4a`) but was never rendered into the MD body. A reader of a corpus file could see ranking order but not magnitude — a 300-upvote comment and a 2-upvote comment looked identical. Same v3-metadata-reduction lineage as the 2026-08-02 date rollback (see this area's `2026-08-02_inline_dates_partial_rollback.md`): another single field carved out of the "no metadata" design because its absence actively misleads the reader, not because the v3 design itself was wrong.

## Decisions

**Field availability.** Post-level `score` already flows through untouched from `/r/{sub}/search` raw child data (`dedup_f4a` already reads `post.get("score")`, confirming it survives fetch). Comment-level `score` already extracted by `walk_comments` (`fetch_posts.py`) as one of the flat 7 fields. No fetch-side change needed — pure rendering addition in `render_posts.py`.

**`format_score(score)`.** Deliberately NOT modeled on `format_date`'s blanket-falsy convention. `format_date` treats `0` as absent because epoch (1970-01-01) is meaningless as a real date. Score `0` is a real, meaningful value (net-zero votes) — collapsing it into "absent" would misrepresent a genuinely balanced-vote item as unscored. Only `None` (key present but null, or key missing via `.get()`) returns `""`.

**Rendered shape:**
- Post header: `Posted: YYYY-MM-DD · N points` directly under `# title` — date and score are independent optional bits, joined with ` · ` only when both present; either can appear alone; the whole line is omitted when neither is present (matches the pre-existing omit-if-empty pattern for the date-only line).
- Comment heading: `### u/author (YYYY-MM-DD, N points)` — date and score joined with `, ` inside one parenthesis, same independent-optionality rule. No change to the tree-grouped structure, prefix (`↳`), or heading-level scheme otherwise.
- Wording chosen as `"N points"` (Reddit's own UI term) rather than `"Score: N"` — reads as natural prose for the RAG chunker rather than a metadata-boilerplate line, consistent with the "no markdown/frontmatter awareness in the chunker" constraint noted in the 2026-05-28 v3 design entry.

**Sort-key hardening (found during unit testing, not part of the original plan).** `render_comments_md`'s three internal sort sites used `c["score"]` directly, which raises `TypeError` if a comment dict carries `score: None` (walk_comments only defaults via `data.get("score", 0)`, which does NOT catch an explicit `null` from the API — only a missing key). Testing a synthetic comment list with a `None`-score entry crashed immediately. Fixed all three sort keys to `c.get("score") or 0` — selection/ranking treats a null score as 0 (never crashes), while `format_score` still renders it as absent (`""`) rather than as `"0 points"`. This is a real behavioral split: the same `None` value is `0` for ranking purposes and `""` (invisible) for display purposes, deliberately, since ranking needs a total order and display needs to distinguish "no data" from "confirmed zero."

## Verification (2026-08-03)

Unit-level: synthetic post dict (`score: 342`) + 3 synthetic comments (one with `score: None`) through `build_markdown`/`render_comments_md` directly — confirmed `"342 points"` in the post header, per-comment scores rendered, the `None`-score comment rendered as `### u/carol` (no parenthesis at all, since it also had no date) without crashing. Confirmed `format_score(0) == "0 points"` and `format_score(None) == ""` as pure-function checks.

End-to-end: live `index_subreddits "coffee grinder recommendation" coffee --skip-index` against `r/coffee` (real venv at `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/reddit-cli/.venv`, this worktree carries none). Run 1: 5 new MDs written (corpus 1355 → 1360). Inspected `Coffee__fucbc7__2020-04-03.md`: post header rendered `Posted: 2020-04-03 · 32 points`; comment headings rendered e.g. `### u/coffffeeee (2020-04-03, 8 points)` and a nested reply `#### ↳ u/khenning (2020-04-03, 19 points)`. Run 2 (identical call, immediately after): 0 new MDs, 5 post_id duplicates reported, corpus stayed at 1360 — dedup (`read_existing_state()`'s `# title`-line regex + filename post_id parsing) unaffected by the score line, since the score sits below the title line, never inside it; confirmed against the ~2600 pre-existing score-less files in the same corpus with zero regressions.

Not evaluated: actual `rag-cli index` chunk-embedding step (skipped, `--skip-index` throughout, per the same constraint as the 2026-08-02 date entry); whether a chunk boundary ever splits a score away from its heading.

## Deferred / Out of Scope

No backfill of existing MDs (pre- or post- this change) with scores — same "old files keep their shape forever" precedent as the date rollback. No change to selection/ranking logic itself (top-10-by-score, F4A dedup-by-score) — this was a pure rendering addition on top of pre-existing selection behavior.
