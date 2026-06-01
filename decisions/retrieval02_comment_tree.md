# Comment Tree

## Status Quo (IST)

`get_post_comments_workflow` (`src/reddit/get_post_comments.py`) fetches post + comment tree from `www.reddit.com/r/{sub}/comments/{id}.json`. Comments are flattened recursively up to `DEPTH=5`. `MIN_SCORE=3` is hardcoded (not exposed as tool parameter). MAX_LIMIT=500, limit floor=25. Spam filtering is opt-in via `filter_spam` parameter — filters AutoModerator, [deleted], bot-suffixed authors, and distinguished comments. Comment body truncated at 500 chars in standard mode; no truncation in focus mode (`comment_id` specified). Focus mode also supports `context` parameter (up to 8 levels) for viewing a specific comment in context.

**Implementation detail:** the workflow silently skips `kind:"more"` MoreComments stubs (`get_post_comments.py:130` — `if comment.get("kind") != "t1": continue`). For this Tool's UX (top-N readable comments) that's acceptable.

**`index_subreddits` comments stage (implemented 2026-05-29):** per net-new post: `GET oauth.reddit.com/r/{sub}/comments/{post_id}` with `sort=top, limit=1000, raw_json=1` (no depth, Bearer auth), 1s sleep between posts. `walk_comments()` collects all `t1` at any depth (skips `more`-stubs). Top 10 by score selected depth-agnostically via `render_comments_md()`. Rendered as tree-grouped MD block (design-v3): depth-0 picks as `### u/author (score N)` threads; picked depth-1/2 replies nested under their parent via `parent_id` match with `↳`/`↳↳` prefixes and `####`/`#####` headings; picked replies whose parent is not in top-10 rendered in `## Standalone replies` section (with their own picked children also nested). No `/api/morechildren` calls. `build_markdown()` emits only `# title` + optional selftext + comments block — no metadata lines (post_id lives in filename). `read_existing_state()` parses post_id from filename stem split on `__`.

**Per-post logging (drilldown production pass):** `fetch_post_comments_md()` logs `comments_fetched=N, top10=min(10,N)` at INFO after `collect_comments()`. `write_new_posts()` logs `md_bytes=B` per post at INFO after `build_markdown()`. Sink: `src/logs/reddit_mcp.log` (configured in `cli.py` `main()`).

## Evidenz

**Comments-Probe (`dev/comments_probe/01_fetch_inspect.py`, Report `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md`, Dataset: 35 Posts from `reddit_posts` Collection, alle aus den 4 claude-Subs):**

| Metric | Value |
|---|---|
| Posts probed | 35 |
| Total `t1` comments fetched | 3329 |
| Total `kind:"more"` stubs | 6 (in 6/35 Posts = 17%) |
| Hidden-Estimate (sum of `more.data.count`) | 5 |
| Posts with ZERO stubs | 29/35 (83%) — single Call hat alles geliefert |
| Coverage range (`t1_total / num_comments_api`) | min 50.0% (Mini-Post-Rauschen), median 97.7%, max 103.0% (Reddit-Count-Inkonsistenz) |
| Depth distribution | 71.6% bei depth 0-1, max-depth 9 (selten) |
| morechildren-Test (1 Call gegen `r/ClaudeAI/1q3t579` Stub) | 3 child IDs sent → 3 t1 zurück, 0 nested Stubs |

**Probe-Conclusion:** Stubs sind in der Praxis irrelevant (0.15% der Comment-Masse hinter Stubs verborgen). `/api/morechildren`-Expansion ist für die Production-Pipeline nicht nötig wenn `sort=top` + `limit=100` verwendet wird. Pragmatik-Pivot: keine weitere empirische Eval, direkt Production-Migration mit Bauch-Pick (Top 10 by Score depth-agnostisch, tree-grouped MD-Format).

Details zur Iteration v1→v2→v3 des MD-Formats und zum Pragmatik-Pivot: `decisions/OldThemes/comments_integration/2026-05-28_probe_and_md_design.md`.

## Recommendation (SOLL)

Pending — Pragma-Pick für Comments-Integration in `index_subreddits` ist designtechnisch crystallisiert (OldThemes-Referenz oben) aber noch nicht Production-Code. SOLL crystallisiert erst wenn (a) der Production-Code shipped ist AND (b) empirische Eval mit echten Production-Daten zeigt ob Top-10-by-Score / Depth-3-Cap / Tree-Grouping das richtige Setup ist.

Direkte `get_post_comments_workflow` CLI (Tool, kein RAG) bleibt unverändert — `DEPTH=5, MIN_SCORE=3` sind etablierte UX-Konvention, kein Refactor-Druck.

## Offene Fragen

- Is MIN_SCORE=3 the right threshold? Should it be lower for niche subreddits where scores are generally low?
- Is DEPTH=5 sufficient for most threads, or does it miss important nested discussions?
- (Comments-Integration in RAG) Content-Hash-Layer für Same-Content/Different-Title-Repost-Comments — deferred, beobachten ob in Production relevant
- (Comments-Integration in RAG) Top-10-by-Score vs alternative Selection-Strategien (Score-Threshold, Engagement-Weighted, Recency-Mixed) — Production-Eval after first user data. **Empirical baseline now available:** per-post `comments_fetched`, `top10`, `md_bytes` land in `src/logs/reddit_mcp.log` — run analysis against log after accumulating production data to inform truncation and selection-strategy decisions.

## Quellen

- `dev/comments_probe/01_fetch_inspect.py` + Report — Empirische Probe für Call-Pattern + Volume + Struktur
- `decisions/OldThemes/comments_integration/2026-05-28_probe_and_md_design.md` — Probe-Findings + Pragmatik-Pivot + MD-Design-Iteration v1→v3
- Reddit_reference Collection: `Endpoints.md` — `/comments/{article}` und `/api/morechildren` API-Semantik (max 100 children/call, serial-only)
