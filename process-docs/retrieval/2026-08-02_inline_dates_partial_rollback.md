
# Inline Post/Comment Dates — Partial Rollback of v3 Metadata Reduction (2026-08-02)

## Context

The 2026-05-28 v3 MD design (see the retrieval area's 2026-05-28 entry) deliberately stripped all metadata except `# title` from rendered MDs, on the grounds that the chunker (`src/rag/chunker.py`) has no markdown/frontmatter awareness — any metadata line ends up embedded as noise. As of 2026-08-02, that tradeoff proved wrong for exactly one field: creation date. Reddit content (model versions, API behavior, tooling advice) is time-sensitive; a 2023 answer reads identically to a 2026 one in a RAG hit with no date signal. User requirement: an absolute, written-out date must be visible INLINE in the content (not relative — a relative date is wrong the moment it's indexed), so every search hit — post or comment chunk — carries a date.

This is a scoped, single-field rollback, not a reversal of the v3 design; all other stripped metadata (author role at post level, permalink, score-in-heading, sub/post-id-as-body-text) stays out.

## Decisions

**Data plumbing.** Post-level `created_utc` already flowed through `fetch_all_subs` untouched (dropped only at render time) — no fetch-side change needed. Comment-level `created_utc` was dropped in `walk_comments` (`fetch_posts.py`) despite being present in the raw API response (confirmed already present in the field-availability list documented in the 2026-05-28 entry) — added as a 7th field alongside the existing `id, parent_id, depth, score, author, body`.

**Format function placement.** `format_date(created_utc)` lives in `render_posts.py` (pure rendering, no I/O) rather than a new shared module — it's a one-line unix-ts→`YYYY-MM-DD` (UTC) conversion, used by both `render_posts.py` internally (post + comment headings) and imported cross-module by `index_subreddits.py` for the filename date. Falsy input (`None`/`0`/`""`) returns `""` rather than letting `datetime.fromtimestamp(0, utc)` render `1970-01-01` — deleted/malformed entries must not silently claim an epoch date.

**Post-level placement:** `Posted: YYYY-MM-DD` directly under the `# title` line, before the `---`/selftext block.
**Comment-level placement:** appended to the existing `### u/author` heading as `### u/author (YYYY-MM-DD)` — no format change to the tree-grouped v3 heading structure otherwise, date suffix simply omitted when absent.

## Filename Regression — the load-bearing part

Filenames gain the date as a third segment: `{sub}__{post_id}__{date}.md` (only when `format_date` returns non-empty; otherwise the legacy 2-segment `{sub}__{post_id}.md` form). Both forms must coexist forever — the existing 636 two-segment files (as of 2026-08-02) are neither re-scraped nor re-indexed nor renamed.

`read_existing_state()` in `index_subreddits.py` parsed `post_id` via `stem.split("__", 1)[1]` — correct for 2 segments (`[sub, post_id]` → index 1 = post_id), but on a 3-segment stem `split("__", 1)` only splits on the FIRST `__`, yielding `["sub", "post_id__date"]` — `post_id__date` would then be compared against `post.get("id")` in `filter_against_existing()`, never match, and the post gets silently re-written every run. Fixed to `stem.split("__")[1]` (unbounded split, always take index 1) — correct for both 2- and 3-segment stems since Reddit post_ids and subreddit names never contain `__`.

## Verification (2026-08-02)

Live run against `/r/ClaudeAI/search` (query `"context window"`, `--skip-index`, throwaway `/tmp/reddit_venv` for `pydoll`/`requests` since the worktree carries no venv):

- Run 1: 5 new posts written, all 5 filenames carried a date segment (e.g. `ClaudeAI__1ssgnfb__2026-04-22.md`) — confirms `created_utc` IS populated on `/r/{sub}/search` responses (previously confirmed for comments only, per the 2026-05-28 entry; now confirmed for posts too).
- Run 2 (identical call, immediately after): 0 new posts, 5 post_id duplicates reported, 0 new files written. Corpus count 636 → 641 (Run 1) → 641 (Run 2, unchanged).
- Direct check of `read_existing_state()` against the live 641-file corpus: 641 post_ids parsed, 0 contain a stray `__` (the tell for the `split("__", 1)` regression re-appearing).
- Pure-function check: `format_date(None) == format_date(0) == format_date("") == ""`; `format_date(1745539200) == "2025-04-25"`.

Rendered sample confirms both post-level `Posted:` line and dated comment headings at depth 0 and nested (`#### ↳ u/... (date)`) render as designed — see `src/reddit/render_posts.py` for the current shape.

## Deferred / Out of Scope

No backfill of the 636 pre-existing files (neither date-in-filename nor date-in-body) — explicitly excluded, consistent with the "old files keep their two-segment names forever" constraint. No re-indexing was run this session (`--skip-index` throughout); chunker-level behavior on the new `Posted:` / `(date)` lines (e.g. whether a 2000-char chunk boundary ever splits a date away from its heading) was not evaluated.
