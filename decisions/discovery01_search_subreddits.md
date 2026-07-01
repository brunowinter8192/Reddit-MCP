# Discovery 01 — search_subreddits

## Status Quo (IST)

OAuth endpoint: `oauth.reddit.com/subreddits/search` via `get_read_headers()` (cached Bearer token, see `decisions/auth03_oauth_token.md`). Limit floor=5, sort=relevance (default). Single-endpoint production path.

**Keyword cap + fallback:** `search_subreddits_workflow()` calls `keyword_fallback()` (from `client.py`) with a closure over `fetch_subreddit_search()`. Query capped at 3 keywords (`query.split()[:3]`). Empty query returns error before any API call. Fallback loop tries 3→2→1 keywords; drops from back; triggers only on 0 results. `keyword_level` logged at INFO.

**None-guard:** `format_subreddits()` uses `s.get('subscribers') or 0` and `s.get('created_utc') or 0` — guards `null` values from private/quarantine/u_-subs (key present with `None`; `.get(key, default)` does not apply default).

## Evidenz

Probes 1-3 in `dev/subreddit_discovery/`. Process documented in `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md`.

Key empirical findings:
- `/subreddits/search` delivers highest volume (up to 100) and best native ordering for description-based topic discovery (probe 1: 48 calls, 48 × HTTP 200)
- `/api/search_reddit_names` is functionally redundant — its results are subsets of `/subreddits/search` results (`claude`: 10/10 overlap; `machine learning`: 9/9 overlap) and lacks subscriber/description metadata (probe 1 observation)
- `/api/subreddit_autocomplete_v2` complements `/subreddits/search` as a safety net: for queries where topic returns fewer than 100 results (e.g. `fastapi`: 36 topic results), autocomplete_v2 supplied 8 unique additions in probe 4
- Subscriber re-sort destroys signal/noise ratio: `machine learning` query had r/MachineLearning at rank 15 behind r/Showerthoughts (34M) and r/nba (17M) — REJECTED (probe 2)
- Reddit's native relevance order from `/subreddits/search` delivers clean top-10 for 5/7 queries (probe 3): high signal for `/btw`×claude (8/10), `context window`×LLM (8/10), `machine learning`×machine learning (9/10), `tshirts socks`×fashion (8/10); medium signal for `rust`×rust (homonym noise game vs language persists regardless of order)

## Offene Fragen

- **Post-selection before indexing.** ~90% of the 81–400 posts per query are low-quality/off-topic. The selection strategy (score threshold, top-N, combined metric) drives indexing latency and output quality. Needs empirical clarification.
- **Persistent-DB policy.** Data stays persistent in the RAG DB. Purge schedule (every few weeks) + trigger still to be defined.
- **Dedup against already-indexed posts.** post_id check as the base, title-hash as an extra layer for crossposts (same content, different post_ids across subs).
- **Crosspost detection.** Probe 5 dedup ratio 1.00 is potentially misleading — based only on post_id, not content. Manual verification of crosspost frequency needed.
- **Score-vs-combined ranking.** Final ranking heuristic (raw `score` vs `score × engagement` vs `score / age`) not yet validated. Derivable empirically from probe 5 top-10 lists.
- **Reddit tokenizer anomalies (probe 6, resolved):** not an API bug. Cases 1–3 (r/ClaudeAI × `/btw`, r/MachineLearning × `context window`, r/learnrust × `rust async tokio`) were transient — eventually-consistent sub index, caught up by probe 6. Case 4 (r/fashion × `tshirts socks`) is a sparse-sub corpus, not a bug — sibling subs (r/streetwear 12, r/malefashionadvice 56, r/femalefashionadvice 13) return non-zero with identical V1 params. Possible production option: opt-in multi-stage recall expansion flag (full query → single dominant term, never drop restrict_sr), default off. See `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md` § API Anomaly Investigation.

## Quellen

- `decisions/OldThemes/discovery01_search_subreddits/subreddit_discovery_2026-05-27.md` — process documentation
- `Reddit_reference: Endpoints.md` — three discovery endpoints API spec
- `dev/subreddit_discovery/` — all three probe scripts and reports
