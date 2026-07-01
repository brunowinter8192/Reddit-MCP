# Logging Activation — Decision Rationale

## Prior State

No logging configuration anywhere in the Reddit project — no `basicConfig`, no `FileHandler`. Existing `logging.info(...)` calls in `index_subreddits.py` and `search_subreddits.py` were silently discarded. Only `logging.warning()` reached stderr (Python's last-resort handler).

## Init Placement: cli.py main()

Candidates considered:
- **`cli.py` main()** — single production entry point; clean; standard. Chosen.
- `index_subreddits.py` module level — fires on any import, including non-CLI usage. Side-effect smell.
- `client.py` module level — imported by all 14 workflow modules; would configure logging on any module import from anywhere. Unacceptable scope.

The task stated "only entry-point is `cli.py`" — module-level init in a workflow file is only warranted if there are multiple entry points without a common root. There isn't one here.

Log file: `src/logs/reddit-cli.log` (relative to `cli.py`; created at runtime). FileHandler only — no StreamHandler. Existing `logging.info(...)` and `logging.warning(...)` calls route automatically; no call-site changes needed.

## Per-Post Metrics — Deferred Truncation Eval Enabler

### What's Logged

| Location | Field | Purpose |
|---|---|---|
| `fetch_post_comments_md()` | `comments_fetched=N` | Total `t1` comments from `walk_comments()` before selection |
| `fetch_post_comments_md()` | `top10=min(10,N)` | Actual count selected (always ≤10) |
| `write_new_posts()` | `md_bytes=B` | Byte-size of final MD written to disk |
| `fetch_all_subs()` | `keyword_level=K, posts_found=M, unique_so_far=U` | Per-sub fallback outcome |

### Why

The open question in `decisions/retrieval02_comment_tree.md` — whether Top-10-by-Score is the right selection strategy, and whether comment-body truncation is needed — cannot be answered without real production data. The Pragmatik-Pivot (see `decisions/OldThemes/retrieval02_comment_tree/`) deferred this to after-production-data.

`md_bytes` is the best proxy for indexing cost and RAG chunk count per post, without requiring changes to the RAG workflow subprocess. `comments_fetched` vs `top10` shows how often the 10-comment cap is actually binding (high ratio = content-rich posts where more selection headroom might help; low ratio = sparse posts where cap doesn't matter).

After accumulating production data: analyze `src/logs/reddit-cli.log` → histogram of `md_bytes` and `comments_fetched` → inform whether truncation adds value and whether 10 is the right cap.
