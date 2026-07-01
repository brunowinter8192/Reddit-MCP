# Comment Tree

## Status Quo (IST)

**`index_subreddits` comments stage (implemented 2026-05-29):** per net-new post: `GET oauth.reddit.com/r/{sub}/comments/{post_id}` with `sort=top, limit=1000, raw_json=1` (no depth, Bearer auth), 1s sleep between posts. `walk_comments()` (in `fetch_posts.py`) collects all `t1` at any depth (skips `more`-stubs). Noise-filtered before top-10 selection via `_is_noise()` in `render_comments_md()` (in `render_posts.py`): drops AutoModerator comments, comments whose body is `[deleted]` or `[removed]` (body check — deleted-account users whose text survives are kept), and bot-disclaimer bodies containing `"i am a bot"` or `"performed automatically"` (case-insensitive). Top 10 by score selected depth-agnostically from the filtered pool. Comment bodies also passed through `strip_reddit_chrome_links()` (in `src/reddit/text_cleaning.py`) at render time: removes `[username](reddit.com/user/...)` user-profile links (zero-content anchors), removes `[Nd ago](reddit.com/r/.../comment/...)` timestamp chrome links, and collapses `[real text](reddit.com/r/.../comment/...)` content-anchor comment-permalink links to anchor text only. Rendered as tree-grouped MD block (design-v3): depth-0 picks as `### u/author` threads (score used internally for top-10 selection but NOT rendered in the heading); picked depth-1/2 replies nested under their parent via `parent_id` match with `↳`/`↳↳` prefixes and `####`/`#####` headings; picked replies whose parent is not in top-10 rendered in `## Standalone replies` section (with their own picked children also nested). No `/api/morechildren` calls. `build_markdown()` (in `render_posts.py`) emits only `# title` + optional selftext (also stripped via `strip_reddit_chrome_links()`) + comments block — no metadata lines (post_id lives in filename). `read_existing_state()` (in `index_subreddits.py`) parses post_id from filename stem split on `__`.

**Per-post logging (drilldown production pass):** `fetch_post_comments_md()` (in `fetch_posts.py`) logs `comments_fetched=N, top10=min(10,N)` at INFO after `collect_comments()` (in `fetch_posts.py`). `write_new_posts()` (in `index_subreddits.py`) logs `md_bytes=B` per post at INFO after `build_markdown()` (in `render_posts.py`). Sink: `src/logs/reddit-cli.log` (configured in `cli.py` `main()`).

## Evidenz

**Comments probe (`dev/comments_probe/01_fetch_inspect.py`, report `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md`, dataset: 35 posts from `reddit_posts` collection, all from the 4 claude subs):**

| Metric | Value |
|---|---|
| Posts probed | 35 |
| Total `t1` comments fetched | 3329 |
| Total `kind:"more"` stubs | 6 (in 6/35 posts = 17%) |
| Hidden estimate (sum of `more.data.count`) | 5 |
| Posts with ZERO stubs | 29/35 (83%) — single call delivered everything |
| Coverage range (`t1_total / num_comments_api`) | min 50.0% (mini-post noise), median 97.7%, max 103.0% (Reddit count inconsistency) |
| Depth distribution | 71.6% at depth 0-1, max depth 9 (rare) |
| morechildren test (1 call against `r/ClaudeAI/1q3t579` stub) | 3 child IDs sent → 3 t1 back, 0 nested stubs |

**Probe conclusion:** stubs are irrelevant in practice (0.15% of comment mass hidden behind stubs). `/api/morechildren` expansion is not needed for the production pipeline when `sort=top` + `limit=100` is used. Pragmatic pivot: no further empirical eval, straight to production migration with a gut pick (top 10 by score, depth-agnostic, tree-grouped MD format).

Details on the v1→v2→v3 MD-format iteration and the pragmatic pivot: `decisions/OldThemes/retrieval02_comment_tree/2026-05-28_probe_and_md_design.md`.

## Offene Fragen

- (Comments integration in RAG) Content-hash layer for same-content/different-title repost comments — deferred, observe whether relevant in production.
- (Comments integration in RAG) Top-10-by-score vs alternative selection strategies (score threshold, engagement-weighted, recency-mixed) — production eval after first user data. **Empirical baseline now available:** per-post `comments_fetched`, `top10`, `md_bytes` land in `src/logs/reddit-cli.log` — run analysis against the log after accumulating production data to inform truncation and selection-strategy decisions.

## Quellen

- `dev/comments_probe/01_fetch_inspect.py` + report — empirical probe for call pattern + volume + structure
- `decisions/OldThemes/retrieval02_comment_tree/2026-05-28_probe_and_md_design.md` — probe findings + pragmatic pivot + MD-design iteration v1→v3
- Reddit_reference collection: `Endpoints.md` — `/comments/{article}` and `/api/morechildren` API semantics (max 100 children/call, serial-only)
