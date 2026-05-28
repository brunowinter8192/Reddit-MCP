# Post Search

## Status Quo (IST)

Post search and listing tools (`search_posts`, `search_subreddit`, `get_hot_posts`, `get_top_posts`, `get_new_posts`, `get_rising_posts`, `search_subreddits`) all use `requests.get` against `www.reddit.com` public JSON endpoints (`/search.json`, `/r/{sub}/hot.json`, etc.) with `raw_json=1`. Limit floor is enforced at 10 (agent cannot go below). MAX_LIMIT=100. `format_posts()` deduplicates results by (title.lower, author.lower) key — highest-scoring post per group is kept, cross-post subreddits listed in output. Selftext preview truncated at 300 chars.

## Evidenz

**Probe 8 — Layer-4 Validation (`dev/subreddit_discovery/08_layer4_top5_per_sub.py`, Report `dev/subreddit_discovery/08_layer4_top5_per_sub_reports/`):**
- 10 L4-Test-Queries × 4 discovered Subs × top-5 by Reddit-relevance = 40 API-Calls, 10 MD-Reports
- 9/10 Gold-Posts HIT, 8 davon auf Rank 1 im primären Sub
- Conclusion: Reddit's Per-Sub-Relevance-Order ist für gut formulierte L4-Queries stark genug — kein post-hoc Reranking nach Score/Engagement nötig

**Probe 9 — Structural Garbage Filter Negative-Result (`dev/subreddit_discovery/09_garbage_filter_probe.py`, Report `dev/subreddit_discovery/09_garbage_filter_probe_reports/`):**
- 8 strukturelle Filter (no-body, upvote_ratio, score+comments-thresholds, title-patterns für Drama/Announcements, title-hash dedup) gegen 200 hand-klassifizierte Posts
- Useful Recall: 68% (39/57 USEFUL überleben), Garbage Recall: 48% (48/100 erwischt)
- Algorithmische Content-Filterung killt mehr USEFUL als sie GARBAGE rettet — Sackgasse für Production
- Title-Hash-Dedup (F4A) funktioniert wie gewünscht für offensichtliche Crossposts, höchst-Score-Instance wird behalten

**Manuelle Eyeball-Klassifikation (`dev/subreddit_discovery/eyeball_classification_report.md`):** 57 USEFUL / 43 PARTIAL / 100 GARBAGE über 200 Posts. Garbage-Pattern-Aufteilung: ~40% topic-abhängig (semantisch), ~40% strukturell erkennbar, ~5% Crosspost-Duplikate.

**Probe 5 (`dev/subreddit_discovery/05_probe_content_search.py`):** Dedup-Ratio per post_id = 1.00 über 4 Subs × 7 Queries. Indiziert dass post_id-Dedup keine Duplikate findet — aber Probe 9 F4A zeigt: Title-Hash-Dedup findet sehr wohl Crossposts (gleicher Title, verschiedene post_ids zwischen Subs).

**02-Probe — End-to-End Indexing Duration (`dev/meta_tool_probe/02_index_5_per_sub.py`, Report `dev/meta_tool_probe/02_index_5_per_sub_reports/2026-05-28_claude_code_workflow_tips.md`, Dataset: `reddit_posts`, Tupel 1: `claude code workflow tips` × 4 claude-Subs, 17 Posts / 69 Chunks):**

| Stage | Duration |
|---|---|
| Stage 1 fetch (4 API calls + 1s sleep each) | 6.38s |
| Stage 2 write Markdown (17 files) | ~0s |
| Stage 3 index (chunk + embed 69 chunks) | 76.59s |
| Stage 4 search (`rag-cli search_hybrid`) | 3.89s |

- Fetch: 20 Posts (5 per Sub, alle unique IDs) → 17 nach F4A-Title-Hash-Dedup (3 Crossposts gedroppt)
- Indexing Bottleneck: 76.6s für 17 Posts / 69 Chunks (~1.11s/Chunk Embedding-Latenz auf Qwen3-8B)
- Extrapolation limit=5 Production: 4 Subs → 15–20 Posts → ~70–80 Chunks → ~75–90s Indexing
- Gold-Post `1oivjvm` (Tupel 1, r/ClaudeAI): gefetcht, 27 Chunks indexiert, erscheint in RAG-Search Rank 2/3/7 von 12; Score-Range 0.9981–0.9999
- F4A-Dedup: 3 Crossposts erkannt, higher-score-Instance behalten — Mechanismus funktioniert wie spezifiziert

## Recommendation (SOLL)

**Change:** `search_subreddit` Production-Migration auf folgende Architektur:

- Eingabe: L4-Query + Liste von Discovery-Subs (aus Tool 1)
- Pro Sub: 1 API-Call `sort=relevance, t=all, limit=5, restrict_sr=true, type=link, raw_json=1` (bland UA, identisch zu Probe-8-Baseline)
- Aggregation: Union über alle Sub-Returns
- **Filter-Layer (einziger):** Title-Hash-Dedup. `hash(post.title.lower().strip())` — bei Hash-Kollisionen behalte Instance mit höchstem Score, droppe alle anderen
- **Kein** algorithmisches Content-Scoring jenseits Reddit's Native-Relevance-Order
- **Kein** Reranking nach Score/Engagement/Combined-Metric
- **Kein** strukturelles Garbage-Filtering (F1-F3 aus Probe 9 explizit verworfen)
- Output: dedup-bereinigter Pool (typisch 15-20 Posts bei 4 Subs)

Begründung: Probe 8 zeigt Reddit's Per-Sub-Relevance ist für gut formulierte L4 ausreichend präzise (8/10 Gold auf Rank 1). Probe 9 zeigt dass algorithmische Garbage-Entfernung den Use-Recall mehr beschädigt als sie Noise reduziert. Pragmatischer Trade-Off: ~50% Garbage im Pool ist akzeptabel als Preis für maximalen Recall und Vermeidung von False-Drops bei technischen PSAs.

Crosspost-Dedup-Logik-Detail (Title-Hash vs Content-Hash) ist Implementation-Scope der nächsten Session.

## Offene Fragen

- **Content-Hash vs Title-Hash für Dedup:** Title-Hash fängt offensichtliche Crossposts. Same-Content / Different-Title (Reposts mit Edits) bleibt offen. Empirisch in Production beobachten ob Häufigkeit Content-Hash-Layer rechtfertigt.
- Limit floor (10) im aktuellen Code — beim Refactor auf 5-per-Sub-Logik wird der Floor neu evaluiert. Server-side oder agent-konfigurierbar?
- L4-Query-Wording-Robustness: Probe 8 T9 zeigt, dass wenn L4 weder Title noch Body matched, Reddit den Post nicht findet. Production-Frage: L4 LLM-vorverarbeiten zu 2-3 Wording-Varianten und Union der Pools? Probe noch ausstehend.

## Quellen

- `dev/subreddit_discovery/08_layer4_top5_per_sub.py` + Reports — Layer-4-Validation
- `dev/subreddit_discovery/09_garbage_filter_probe.py` + Reports — Negative-Result Structural Filtering
- `dev/subreddit_discovery/eyeball_test_suite.md` — 10 4-Layer-Tupel mit Gold-Posts
- `dev/subreddit_discovery/eyeball_classification_report.md` — manuelle Klassifikation 200 Posts
- `decisions/OldThemes/subreddit_discovery_2026-05-27.md` — vollständiger Process-Trail (Probes 1–9, 4-Layer-Methodology, Production-Direction-Decision)
