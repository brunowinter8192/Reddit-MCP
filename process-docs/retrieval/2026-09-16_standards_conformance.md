# Comment/Docstring Removal + DOCS.md Reformat — Standards Conformance (2026-09-16)

## What This Covers

Milestone 2 of the module-standards-conformance pass: every comment except the three section markers (`# INFRASTRUCTURE`, `# ORCHESTRATOR`, `# FUNCTIONS`) and every docstring removed project-wide; every `DOCS.md` in a touched directory rewritten to the fixed Role/Public Interface/Flow/Modules/State format. This file covers the `retrieval` area (`dev/retrieval/*.py` and the retrieval-relevant slice of `src/reddit/DOCS.md`, i.e. `fetch_posts.py`, `index_subreddits.py`, `render_posts.py`, `text_cleaning.py`). Sibling entries in the `auth`, `delivery` and `discovery` areas cover those areas.

## Triage Method

Per comment: if its substance was already stated in the owning `DOCS.md` (as it stood before this pass) or an existing `process-docs` entry, it was deleted with nothing relocated. If not, its substance was moved here verbatim before deletion. Zero code lines changed — this pass only removed comment/docstring text and rewrote markdown.

## Triage Result

| File | Hits (doc+com) | Deleted (covered) | Relocated |
|---|---|---|---|
| dev/retrieval/01_payload_limits.py | 23 | 19 | 4 |
| dev/retrieval/02_search_dedup.py | 14 | 13 | 1 |
| dev/retrieval/03_index_and_search.py | 20 | 17 | 3 |
| dev/retrieval/04_index_5_per_sub.py | 14 | 14 | 0 |
| dev/retrieval/05_fetch_inspect.py | 3 | 3 | 0 |
| dev/retrieval/06_single_call_topn_stability.py | 12 | 9 | 3 |
| dev/retrieval/A_reclean_corpus.py | 10 (1 docstring + 9 comments) | 9 | 1 |
| dev/retrieval/fetch_inspect_report.py | 7 | 7 | 0 |
| dev/retrieval/fetch_inspect_tree.py | 6 | 6 | 0 |
| dev/retrieval/inspect_full_post_body.py | 6 | 4 | 2 |
| dev/retrieval/single_call_stability_report.py | 8 | 8 | 0 |
| src/reddit/browser.py | 7 | 7 | 0 |
| src/reddit/client.py | 8 | 8 | 0 |
| src/reddit/fetch_posts.py | 8 | 8 | 0 |
| src/reddit/index_subreddits.py | 12 | 12 | 0 |
| src/reddit/render_posts.py | 9 | 9 | 0 |
| src/reddit/text_cleaning.py | 2 | 2 | 0 |

The `A_reclean_corpus.py` module docstring (Usage/Flags block) was judged already-covered: its substance — dry-run default, `--apply` backs up then overwrites, `--corpus DIR` override — is stated in `DOCS.md`'s Purpose bullet for that module almost verbatim. Deleted whole, nothing relocated from the docstring itself.

## Relocated Comments

**`dev/retrieval/01_payload_limits.py`, constant `POSTS`:**
```
("claudeai", "1tfjja8"),   # ~52 comments — context tools post
("claudeai", "1tob45x"),   # ~188 comments — leaderboard post
# third post fetched dynamically from r/rag at runtime
```
Substance: the two hardcoded posts were picked for their comment-count profile (a ~52-comment post and a ~188-comment post, to span the probe's comment-tools workload range); a third, lower-traffic post is not hardcoded but fetched dynamically from `r/rag` at runtime.

**`dev/retrieval/01_payload_limits.py`, function `_fetch_dynamic_post()`:**
```
# Fetch first post_id from r/rag for the dynamic low-traffic 3rd probe post
```
Substance: `r/rag` was deliberately chosen as the source for the dynamic third post because it is a low-traffic subreddit, giving the probe stack a low-comment-count data point alongside the two hardcoded higher-traffic posts.

**`dev/retrieval/02_search_dedup.py`, constant block (`PROJECT_ROOT`/`VENV_PYTHON`):**
```
# Worktree: .venv lives in main repo (3 levels above worktree root); fall back to sys.executable
```
Substance: when this probe runs from a git worktree (rather than the main repo checkout), the project's `.venv` is not inside the worktree — it lives three directory levels above the worktree root, in the main repo. The script falls back to `sys.executable` if that computed path does not exist.

**`dev/retrieval/03_index_and_search.py`, constant `GROUND_TRUTH_POST`:**
```
GROUND_TRUTH_POST = "1tfjja8"   # canonical context-window post, implicit recall signal
```
Substance: post `1tfjja8` is used as an implicit recall signal in this probe's Observations section — its presence or absence in the top-12 RAG search results is reported as a canary for whether the query's canonical answer post survived the fetch → index → search pipeline.

**`dev/retrieval/03_index_and_search.py`, function `stage3_index()`:**
```
del_out = run_subprocess(
    [str(RAG_CLI), "delete", "--collection", COLLECTION],
    cwd=RAG_ROOT, tolerant=True,
)
# Delete existing collection — tolerant, may not exist on first run
```
```
stdout = run_subprocess(
    [str(RAG_PYTHON), "workflow.py", "index-dir",
     "--input", f"data/documents/{COLLECTION}", "--force"],
    cwd=RAG_ROOT,
)
# Index — --force bypasses indexed_files hash-skip after delete
```
Substance: `tolerant=True` on the collection-delete call exists because on a first-ever run the ephemeral `reddit_meta_probe` collection does not exist yet, so a non-tolerant delete would raise. `--force` on `index-dir` exists because after a fresh delete, `workflow.py`'s incremental hash-skip logic (which compares against `indexed_files`) would otherwise skip every file as "already indexed" from a prior run's hash record — `--force` bypasses that skip.

**`dev/retrieval/06_single_call_topn_stability.py`, module-level import block:**
```
# Production OAuth auth — POC for Read-path migration (user-authorised src import)
# Loaded via importlib to satisfy dev/ hook while reusing production auth unchanged.
```
Substance: this probe loads `src/reddit/client.py` via `importlib.util.spec_from_file_location` rather than a normal `from src.reddit.client import ...` statement, specifically to satisfy a `dev/` import-isolation hook that would otherwise flag a dev script importing directly from `src/`, while still exercising the real, unmodified production OAuth code (not a reimplementation) — explicitly user-authorised for this one probe as a proof-of-concept for the eventual Read-path migration.

**`dev/retrieval/06_single_call_topn_stability.py`, function `build_top10_analysis()`:**
```
margin = rank10_score - highest_loaded_score  # positive = loaded is safely below rank-10
```
Substance: the sign convention of `margin` is that a positive value means the best stub-hidden (`loaded`) comment scores below the rank-10 cutoff — i.e., the single-call top-10 is safe. A negative or zero margin would mean a stub-hidden comment could displace a true top-10 entry.

**`dev/retrieval/A_reclean_corpus.py`, function `_alnum_check_all()`:**
```
# Alnum accounting: chars removed are only from stripped/collapsed link patterns
```
Substance: this function is a distinct verification technique from the safety check in `_safety_check_all()` — it counts alphanumeric characters before/after cleaning on every changed line and asserts the delta equals exactly the alnum characters consumed by the stripped/collapsed link patterns, catching any unintended character loss that the external-link/post-link safety check would not (that check only compares link sets, not raw character counts).

**`dev/retrieval/inspect_full_post_body.py`, function selecting the diagnostic post:**
```
# No match in first 5 — retry with limit=25
# Still no match — return longest selftext
```
Substance: the post-selection fallback is two-staged — if none of the first 5 fetched posts has selftext ≥ `MIN_SELFTEXT` chars, the script retries the same query with `limit=25`; if still no match at that wider limit, it gives up on the length threshold and returns whichever post (of the 25) has the longest selftext, rather than failing outright.

## Salvage from DOCS.md (dev/retrieval/)

`dev/retrieval/DOCS.md` carried a `Gotchas` section. `Gotchas` is not one of the five allowed headings in the new fixed format, so it was cut. Verbatim, before the cut:

- Scripts 01-06 take no CLI flags — all parameters are module-level constants; edit the constants block to change the input stack.
- Probes 01-03 and `inspect_full_post_body.py` hit the public `www.reddit.com` JSON endpoints, now IP-blocked (403) — re-running requires porting to `oauth.reddit.com` + Bearer headers.
- 1s sleep between calls throughout as rate-limit cushion.

## Salvage from src/reddit/DOCS.md

`src/reddit/DOCS.md` carried a `Gotchas` section covering three files; the whole section was cut for the same reason. The `fetch_posts.py` bullet is retrieval-relevant and reproduced here verbatim; the other two bullets (`browser.py`, `search_subreddits.py`) are salvaged in the `auth` and `discovery` area entries respectively.

- **fetch_posts.py** — `_fetch` closure in `fetch_all_subs()` uses `_sub=sub` default-arg to capture per-iteration sub value (avoids late-binding closure bug).

`src/reddit/DOCS.md` also carried three Purpose paragraphs (`fetch_posts.py`, `index_subreddits.py`, `render_posts.py`) that mixed module-level purpose with function-by-function internal-mechanism detail, which the new format's "Modules only — no function-level detail" rule does not allow. Each was trimmed to a one-line module purpose; the full pre-trim text is salvaged verbatim below.

**`fetch_posts.py`, pre-trim Purpose:**
> OAuth network I/O for post and comment fetching. `fetch_all_subs(query, subreddits, headers, limit=LIMIT, sort_by="relevance")` fans out across subreddits with `keyword_fallback()`; passes `limit`+`sort_by` to `fetch_sub_posts()` via a `_fetch` closure (`_sub=sub, _sort_by=sort_by` default-args capture per-iteration values, same late-binding-avoidance pattern for both). `fetch_sub_posts(sub, query, headers, limit=LIMIT, sort_by="relevance")` hits `oauth.reddit.com/r/{sub}/search` with caller-controlled `limit` (default 5) and `sort` (`relevance` or `hot` — `t` stays `"all"` regardless, `hot` weights recency internally). `fetch_all_comments()` + `fetch_post_comments_md()` fetch and render comment trees per post. `collect_comments()` + `walk_comments()` extract the flat `t1` list (`id, parent_id, depth, score, author, body, created_utc`) from the raw API response. Both `except` blocks narrow to `requests.exceptions.RequestException` — structural bugs (e.g. `KeyError` on changed response shape) fly; transport/HTTP/JSON-decode failures degrade gracefully (logged + return empty).

**`index_subreddits.py`, pre-trim Purpose:**
> Pipeline orchestrator + collection-side logic. `index_subreddits_workflow(query, subreddits, skip_index=False, limit=5, sort_by="relevance")` coordinates: fetch (via `fetch_posts.py`, passing `limit`+`sort_by`) → cross-batch dedup (`read_existing_state()` + `filter_against_existing()`) → intra-batch F4A (`dedup_f4a()`) → comment fetch (via `fetch_posts.py`) → write MDs (`write_new_posts()`, renders via `render_posts.py`) → optional RAG index (`run_index()` + `get_collection_stats()`). Used by both `index_subreddits` (limit=5, 1+ subs) and `deep` (limit=50, 1 sub) CLI subcommands, both taking `--sort-by relevance|hot` (default `relevance`, plumbed to `fetch_all_subs`; `search_subreddits`' own `--sort-by relevance|activity` is a separate flag on a separate subcommand, no collision). `build_summary()` is a pure string builder — includes `sort_by` in "Run details" so a summary always names the mode used; `run_index()` + `get_collection_stats()` are called in the orchestrator's non-skip branch and passed as arguments. Empty query guard returns error before token acquisition. `run_index()` raises `RuntimeError` on non-zero exit from `rag-cli index`; the workflow catches it and returns a "INDEXING BLOCKED" summary string (staged posts + retry command, also naming `sort_by`) instead of calling `build_summary()` — the busy case ("busy"/"locked"/"in use" in stderr) is named distinctly from a general failure. `write_new_posts()` names files `{sub}__{id}__{date}.md` when the post's `created_utc` is known, else falls back to the legacy `{sub}__{id}.md` (no date). `read_existing_state()` parses post_id as `stem.split("__")[1]` — works for both the 2-segment legacy form and the 3-segment dated form; must NOT be changed to `split("__", 1)` (that only strips the first `__`, leaving `id__date` as a bogus post_id on 3-segment files and defeating dedup).

**`render_posts.py`, pre-trim Purpose:**
> Pure MD rendering, no I/O. `format_date(created_utc)` converts a unix timestamp to `YYYY-MM-DD` (UTC); falsy input (`None`/`0`/`""`) returns `""` — never renders the epoch date for missing/malformed timestamps. `format_score(score)` renders `"N points"`; only `None` (genuinely absent) returns `""` — `0` is a real score (net-zero votes), not treated as missing, unlike `format_date`'s blanket falsy check. `_is_noise()` (module-level predicate, extracted from `render_comments_md()`) drops AutoModerator, `[deleted]`/`[removed]` bodies, bot-disclaimer text. `render_comments_md()` filters the comment pool via `_is_noise()`, selects top-10 by score (`c.get("score") or 0` at every sort site — tolerates a comment dict with `score: None`), then passes each body through `strip_reddit_chrome_links()` before rendering into depth-0 threads with nested replies (design-v3 tree-grouped format). Comment headings render as `### u/author (YYYY-MM-DD, N points)`; date and score are independent optional bits joined with `, ` inside one parenthesis, whichever (or neither) is present. `build_markdown()` assembles the final per-post MD: `# title` + `Posted: YYYY-MM-DD · N points` (either bit independently omitted if absent, whole line omitted if both absent) + optional selftext (also stripped) + comments block — 2026-05-28's metadata reduction stands for every other field, partially rolled back for date (2026-07) and score (2026-08, selection-vs-rendering gap: score drove ranking but was invisible to the reader).

These three paragraphs already restated most of what `process-docs/retrieval/2026-05-28_probe_and_md_design.md`, `2026-08-02_inline_dates_partial_rollback.md` and `2026-08-03_score_rendering.md` cover — this salvage exists so the exact prior `DOCS.md` wording is not lost, not because the underlying facts are undocumented elsewhere.

## Verification

Per-file LOC before → after:
`01_payload_limits.py` 367→347, `02_search_dedup.py` 315→301, `03_index_and_search.py` 388→369, `04_index_5_per_sub.py` 371→357, `05_fetch_inspect.py` 80→77, `06_single_call_topn_stability.py` 243→233, `A_reclean_corpus.py` 194→169 (9 comment lines + 16 docstring lines), `fetch_inspect_report.py` 248→241, `fetch_inspect_tree.py` 236→230, `inspect_full_post_body.py` 96→90, `single_call_stability_report.py` 198→191, `browser.py` 117→110, `client.py` 91→83, `fetch_posts.py` 105→97, `index_subreddits.py` 215→203, `render_posts.py` 120→111, `text_cleaning.py` 32→30.
`ast.parse` succeeds pre- and post-edit for every file. A line-by-line diff against the pre-edit copies shows only comment/docstring-text removals (whole-line deletions, or trailing-comment stripping that leaves the code token identical) — no code line was altered, reordered, or added.
