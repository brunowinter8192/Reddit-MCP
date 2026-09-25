# Phase 5 - fallback / tripwire audit (2026-09-25)

## Rule applied
A default or swallowed exception stays only if the condition was observed (evidence) and the firing is logged. Everything else is removed so the code raises KeyError / RequestException / ValueError.

## Observed (kept)
- `subscribers` is `null` for private/quarantine/`u_` subs (evidence: process-docs/discovery, `discovery_state_2026-07.md`). Kept as `count_subscribers` in `search_subreddits.py`; now logs `search_subreddits: r/<name> subscribers null, rendering 0`. Shown via python -c with a synthetic `subscribers: None` payload: log line printed, output `r/q_sub (0)`.
- Selftext `[removed]`/`[deleted]` and comment bodies `[removed]`/`[deleted]` (evidence: `reddit_content_cleaning.md`, 33/13 comments). Kept (value-based, not a default).
- Expired token in cache: normal path, logged.

## Removed (not observed)
- All `.get(key, default)` / `or 0` / `or ""` on Reddit fields in client, fetch_posts, index_subreddits, render_posts, search_subreddits.
- `except Exception` around the token cache, `except RequestException` in both fetches, `except RuntimeError` (INDEXING BLOCKED return) and `except Exception` in `get_collection_stats`. Consequence: one failed HTTP call aborts the whole run before any MD is written (write happens after comment fetch); a failing `rag-cli index` raises RuntimeError with the "staged, not lost" text.
- `parse_chunk_count` / `get_collection_stats` no longer return 0 on an unmatched regex; they raise ValueError.
- `format_date` falsy branch, `format_score(None)`, and the optional-metadata joins in `render_posts.py`: date and score are always rendered ("Posted: D · N points", "(D, N points)"). Filenames always carry the date.
- `_comments_md` is set on every post by `fetch_all_comments` before `write_new_posts`, so `post["_comments_md"]` is direct.
- Kept structural: `children_of.get(fullid, [])` (internal grouping dict, not a Reddit field).

## Live verification
Worktree `cli.py` via the project venv python (the `~/.local/bin/reddit-cli` wrapper runs the main checkout, not the worktree).
- `search_subreddits "coffee grinder"`: completed, 12+ lines, no KeyError.
- `index_subreddits "coffee grinder recommendation" coffee --skip-index`: 5 posts, all duplicates (comments stage not exercised).
- `deep "descaling frequency" espresso --skip-index --sort-by hot`: 13 posts with comments fetched and rendered, no KeyError. Inspected `espresso__1vgukf1__2026-08-06.md`: `Posted: 2026-08-06 · 3 points`, comment headings `### u/... (2026-08-06, 8 points)`.
- `get_collection_stats()` against the live rag-cli: returned (3601, 11979), regex matches.
- Not exercised live: `run_index` / `parse_chunk_count` (would index into the production collection).

## Corpus side effect
The deep run wrote 13 MD files into `rag-cli/data/documents/reddit-cli-posts/` (`--skip-index`, so never indexed; `rag-cli list_documents reddit-cli-posts --document 'espresso__%'` = "No documents"). `rag-cli delete --document` on one file reported "Deleted 0 chunks" and removed the file; a hook blocked repeating it for the other 12 (suggests collection-wide delete, which must NOT be used). File list: /tmp/new_p5.txt (may be gone).

## Hook facts
- dev/ scripts may not import from src/; use python -c against the real modules.
- The CLI wrapper blocks `--limit` on `search_subreddits`.
- Chained rag-cli calls with a pipe are blocked.
