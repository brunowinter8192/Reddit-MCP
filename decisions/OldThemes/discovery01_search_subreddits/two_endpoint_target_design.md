# Two-Endpoint Discovery — Target Design (not migrated)

Design worked out during the subreddit-discovery probes but NOT yet in production. Current production (`decisions/discovery01_search_subreddits.md` IST) uses a single `/subreddits/search` call. This file preserves the target shape for a later migration decision.

## Proposed architecture

Parallel calls to `/subreddits/search` and `/api/subreddit_autocomplete_v2`, dedup by `display_name` (case-insensitive), output top-N with metadata (subscribers, NSFW, description preview, source-of-match). No subscriber re-sort.

Caller picks the umbrella term (Oberbegriff) — narrowest term with subreddit communities. Rule: use the literal query when `r/<query>` exists; broaden only when no community matches the literal query. Tool does no umbrella-term inference.

## Reference implementation

`dev/subreddit_discovery/04_final_two_endpoint_dedup.py` is the working reference. Production migration target: `src/reddit/search_subreddits.py`, after pipeline validation.

## Open at design time

- Output format for production (MD table vs JSON-structured) — decide at migration time.
- Whether to lower default top-N from 10 to 5 for narrow queries — observe usage patterns after pipeline validation.
- Homonym disambiguation for `rust` (game vs language) — may require umbrella-term refinement in the tool description ("rust programming" not "rust").
