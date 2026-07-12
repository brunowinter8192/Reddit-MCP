# reddit-cli/

## Role

Root of the Reddit research pipe. Holds the single entry-point module `cli.py`; all domain logic lives in `src/reddit/` (see `src/reddit/DOCS.md`). Touch this level only to change CLI dispatch, argument parsing, or logging setup — not pipeline behavior.

## Public Interface

`cli.py` — argparse dispatcher for 3 subcommands: `search_subreddits` (community discovery), `index_subreddits` (post+comment indexing into RAG), `deep` (single-sub deep-dive). Wrapped by `~/.local/bin/reddit-cli`. All reads use OAuth Bearer (cached); `www.reddit.com` is IP-blocked. Retrieval is out-of-band via `rag-cli search_hybrid` (RAG project).

## Flow

`~/.local/bin/reddit-cli` → `cli.py` argparse → dispatches to a `*_workflow()` in `src/reddit/` → workflow returns a plain `str` → `cli.py` prints it directly.

## Modules

### cli.py (77 LOC)

**Purpose:** argparse dispatcher for the 3 subcommands; configures logging.
**Reads:** CLI args.
**Writes:** stdout (workflow return string); log sink `src/logs/reddit-cli.log`.
**Called by:** `~/.local/bin/reddit-cli` wrapper.
**Calls out:** `src.reddit.search_subreddits`, `src.reddit.index_subreddits` (workflow functions).

## Documentation Tree

- [src/DOCS.md](src/DOCS.md) — `src/` package hub → reddit domain
- `process-docs/retrieval/crosspost_research.md` — crosspost dedup research (rationale for client-side title-hash dedup in `dedup_f4a()`, `index_subreddits.py`)
