# reddit-cli/

## Role

Root of the Reddit research pipe. Holds the single entry-point module `cli.py`; all domain logic lives in `src/reddit/` (see `src/reddit/DOCS.md`). Touch this level only to change CLI dispatch, argument parsing, or logging setup — not pipeline behavior.

## Public Interface

`cli.py` — argparse dispatcher for 3 subcommands: `search_subreddits` (community discovery), `index_subreddits` (post+comment indexing into RAG), `deep` (single-sub deep-dive). Wrapped by `~/.local/bin/reddit-cli`. All reads use OAuth Bearer (cached); `www.reddit.com` is IP-blocked. Retrieval is out-of-band via `rag-cli search_hybrid` (RAG project).

## Flow

`~/.local/bin/reddit-cli` → `cli.py` argparse → dispatches to a `*_workflow()` in `src/reddit/` → workflow returns a plain `str` → `cli.py` prints it directly.

## Modules

### cli.py (94 LOC)

**Purpose:** argparse dispatcher for the 3 subcommands; configures logging. `--sort-by` exists on all 3 subcommands but with DIFFERENT choice sets: `relevance|activity` on `search_subreddits` (community search), `relevance|hot` on `index_subreddits`/`deep` (post search) — independent subparser namespaces, no collision.
**Reads:** CLI args.
**Writes:** stdout (workflow return string); log sink `src/logs/reddit-cli.log`.
**Called by:** `~/.local/bin/reddit-cli` wrapper.
**Calls out:** `src.reddit.search_subreddits`, `src.reddit.index_subreddits` (workflow functions).

## State
- `src/logs/reddit-cli.log` — configured and owned by `cli.py` `main()` (the only logging init point in the project); read by no code, written to by any `logging.info`/`logging.warning` call in `src/reddit/` during a CLI invocation.
