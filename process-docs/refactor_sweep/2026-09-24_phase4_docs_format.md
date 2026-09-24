# Phase 4 Step 2 - DOCS.md format (2026-09-24)

## What was done
- All Purpose lines cut to <= 25 words; every named function/constant removed from all DOCS.md (docs-drift-check: 0 findings).
- src/DOCS.md: added Flow and State, removed the `__init__.py` module heading (it stays in Public Interface).
- Deleted `.drift-whitelist.txt` (docs-drift-check has no whitelist mechanism any more).
- LOC in module headings verified against `wc -l`.

## Salvage from DOCS.md (cli.py Purpose)
`--sort-by` exists on all 3 subcommands but with DIFFERENT choice sets: `relevance|activity` on `search_subreddits` (community search), `relevance|hot` on `index_subreddits`/`deep` (post search) - independent subparser namespaces, no collision.

## Salvage from src/reddit/DOCS.md
- client.py: disk-cached Bearer, JWT exp check, 300s margin; shared query helper does a 3-keyword cap, drop-from-back retry on 0 results, empty-query guard.
- search_subreddits.py: output is one line per sub `r/<name> (<subscribers>)`.
- text_cleaning.py: removes `[username](reddit.com/user/...)` profile links (zero-content anchors), removes `[Nd ago](reddit.com/r/.../comment/...)` timestamp links, and collapses `[real text](reddit.com/r/.../comment/...)` content-anchor comment-permalink links to anchor text only. External links and reddit post links are untouched.
- index_subreddits.py: dedup is cross-batch + intra-batch (F4A); dedup state is read from existing `*.md` filenames and `# title` lines.
- Flow fragments: search_subreddits = keyword fallback -> subreddits/search -> format; index_subreddits = headers -> per-sub fetch with keyword fallback -> dedup -> comments -> write MDs -> `run_index` (rag-cli); deep = index_subreddits with limit=50 for a single sub (index default limit=5).

## Salvage from dev/retrieval/DOCS.md
- 01_payload_limits reads module-level constants for queries, subreddits, users, posts and comment-filter variants.
- 03_index_and_search takes query, sort modes and limit constants; 04_index_5_per_sub takes query, subs, limit, collection and gold-post-id constants (gold `1oivjvm`, `reddit_posts`).
- A_reclean_corpus has a default corpus path constant pointing at the live `reddit-cli-posts` RAG corpus.
