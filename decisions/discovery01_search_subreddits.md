# Discovery 01 — search_subreddits

## Status Quo (IST)

Single endpoint: `www.reddit.com/subreddits/search.json`, limit floor=5, sort=relevance (default). Returns raw children list via `fetch_subreddit_search()`.

**Keyword cap + fallback (drilldown production pass):** `search_subreddits_workflow()` calls `keyword_fallback()` (from `client.py`) with a closure over `fetch_subreddit_search()`. Query is split and capped at 3 keywords (`query.split()[:3]`). Empty query returns "Empty query — provide 1-3 keywords." before any API call. Fallback loop tries 3→2→1 keywords; drops from back; first keyword always retained. Triggers only on 0 results — first non-zero result wins and breaks immediately. `keyword_level` is logged at INFO.

**None-guard (drilldown production pass):** `format_subreddits()` uses `s.get('subscribers') or 0` and `s.get('created_utc') or 0` — guards against Reddit returning `null` for private/quarantine/u_-subs where `.get(key, default)` returns `None` (key present, value null; default does not apply). Without the guard, `f"{None:,}"` and `time.time() - None` both raise `TypeError`.

Two-endpoint architecture (SOLL below) is still pending migration.

## Evidenz

Probes 1-3 in `dev/subreddit_discovery/`. Process documented in `decisions/OldThemes/subreddit_discovery_2026-05-27.md`.

Key empirical findings:
- `/subreddits/search` delivers highest volume (up to 100) and best native ordering for description-based topic discovery (probe 1: 48 calls, 48 × HTTP 200)
- `/api/search_reddit_names` is functionally redundant — its results are subsets of `/subreddits/search` results (`claude`: 10/10 overlap; `machine learning`: 9/9 overlap) and lacks subscriber/description metadata (probe 1 observation)
- `/api/subreddit_autocomplete_v2` complements `/subreddits/search` as a safety net: for queries where topic returns fewer than 100 results (e.g. `fastapi`: 36 topic results), autocomplete_v2 supplied 8 unique additions in probe 4
- Subscriber re-sort destroys signal/noise ratio: `machine learning` query had r/MachineLearning at rank 15 behind r/Showerthoughts (34M) and r/nba (17M) — REJECTED (probe 2)
- Reddit's native relevance order from `/subreddits/search` delivers clean top-10 for 5/7 queries (probe 3): high signal for `/btw`×claude (8/10), `context window`×LLM (8/10), `machine learning`×machine learning (9/10), `tshirts socks`×fashion (8/10); medium signal for `rust`×rust (homonym noise game vs language persists regardless of order)

## Recommendation (SOLL)

Two-endpoint architecture: parallel calls to `/subreddits/search` and `/api/subreddit_autocomplete_v2`, dedup by `display_name` (case-insensitive), output top-N with metadata (subscribers, NSFW, description preview, source-of-match). No subscriber re-sort.

Caller picks Oberbegriff (umbrella term) — narrowest term with subreddit communities. Rule: use literal query when `r/<query>` exists; broaden only when no community matches the literal query. Tool does no Oberbegriff inference.

Implementation: `dev/subreddit_discovery/04_final_two_endpoint_dedup.py` is the working reference. Production migration to `src/reddit/search_subreddits.py` after pipeline validation.

## Offene Fragen

- Output format for production (MD-Table vs JSON-structured) — decide at migration time
- Whether to lower default top-N from 10 to 5 for narrow queries — observe usage patterns after pipeline validation
- Homonym disambiguation for `rust` (game vs language) — may require Oberbegriff refinement in tool description ("rust programming" not "rust")
- **Post-Selection vor Indexing.** 90% der 81–400 Posts pro Query sind low-quality/off-topic. Selection-Strategie (Score-Threshold, Top-N, combined-metric) bestimmt Indexing-Latenz und Output-Qualität. Empirische Klärung nötig.
- **Persistent-DB-Policy.** Daten bleiben in der RAG-DB persistent. Purge-Schedule (alle paar Wochen) + Trigger noch zu definieren.
- **Dedup gegen schon-indizierte Posts.** post_id-Check als Basis, Title-Hash als zusätzliche Schicht für Crossposts (gleicher Inhalt, verschiedene post_ids zwischen Subs).
- **Crossposts-Erkennung.** Probe 5 Dedup-Ratio 1.00 ist potentiell irreführend — basiert nur auf post_id, nicht auf Inhalt. Manual Verification der Crossposts-Häufigkeit nötig.
- **Score-vs-Combined-Ranking.** Final-Ranking-Heuristik (raw `score` vs `score × engagement` vs `score / age`) noch nicht validiert. Empirisch aus Probe 5 Top-10-Listen ableitbar.
- **Reddit Tokenizer-Anomalien (Probe 6, aufgelöst):** kein API-Bug. Cases 1–3 (r/ClaudeAI × `/btw`, r/MachineLearning × `context window`, r/learnrust × `rust async tokio`) transient — eventually-consistent Sub-Index, bei Probe 6 aufgeholt. Case 4 (r/fashion × `tshirts socks`) ist sparser Sub-Korpus, kein Bug — Geschwister-Subs (r/streetwear 12, r/malefashionadvice 56, r/femalefashionadvice 13) liefern Non-Zero mit identischen V1-Params. Production: optional Multi-Stage Recall-Expansion als opt-in Flag (full query → single dominant term, restrict_sr nie droppen), default off. Siehe `decisions/OldThemes/subreddit_discovery_2026-05-27.md` § API Anomaly Investigation.

## Quellen

- `decisions/OldThemes/subreddit_discovery_2026-05-27.md` — process documentation
- `Reddit_reference: Endpoints.md` — three discovery endpoints API spec
- `dev/subreddit_discovery/` — all three probe scripts and reports
