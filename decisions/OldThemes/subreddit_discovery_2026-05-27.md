# Subreddit Discovery — Iteration Trail (2026-05-27)

## Was diese Phase gemacht hat

Drei Probe-Iterationen zur Subreddit-Discovery-Frage, ausgelöst durch das Pivot zum Meta-Tool und den Bedarf an Subreddit-Restricted Search statt globalem `search_posts`. Empirische Validierung welche Reddit-API-Endpoints für Discovery funktionieren und wie das Output-Ranking sein sollte.

## Probe 1 — Endpoint Comparison

Setup: 3 Endpoints × 16 Search-Strings (7 Queries + Term-Splits für Multi-Word) = 48 API-Calls. Alle 48 × HTTP 200. Endpoints:
- `/subreddits/search` (full-text match auf title+description)
- `/api/search_reddit_names` (name-prefix match, gibt nur Name-Strings zurück)
- `/api/subreddit_autocomplete_v2` (fuzzy/typeahead, subscriber-boosted)

Findings:
- `/subreddits/search` liefert das höchste Volumen: bis zu 100 Ergebnisse für `claude`, `machine learning`, `rust`; `fastapi` nur 36 (weniger Communities mit FastAPI im Namen/Description).
- `/api/search_reddit_names` ist funktional ein Subset von `/subreddits/search`: für `claude` überlappen alle 10 zurückgegebenen Namen zu 100% mit den `/subreddits/search`-Ergebnissen; für `machine learning` 9/9, für `fastapi` 2/2 (FastAPI, FastAPIShare). Kein einzigartiger Discovery-Beitrag für gut-getroffene Queries.
- `/api/subreddit_autocomplete_v2` liefert full metadata (subscribers, description) und überlappt bei single-word queries stark mit `/subreddits/search` (`claude`: 10/10 Overlap). Residual-Nutzen als Safety-Net für name-prefix hits, die `/subreddits/search` description-matching möglicherweise verpasst.
- Literal Multi-Word-Queries (`rust async tokio`) liefern kaum Ergebnisse: `/subreddits/search` → 2, names → 1, autocomplete → 1. Term-Splits (`rust` → 100, `tokio` → 54) sind notwendig.
- `/api/search_reddit_names` hat keinen Subscriber/Description-Output: für das Meta-Tool nutzlos als primäres Endpoint.

Referenz: `dev/subreddit_discovery/01_probe_endpoint_compare.py` + `01_probe_endpoint_compare_reports/2026-05-27_initial.md`.

## Probe 2 — Oberbegriff + Subscriber Re-Sort

Setup: 7 Calls, je 1 Call auf `/subreddits/search`, Oberbegriff als Query-String (z.B. `claude` → `agentic AI`), top-100 Resultate nach `subscribers` absteigend sortiert, top-20 ausgegeben.

Findings:
- Subscriber Re-Sort DESTROYS Signal/Noise: Mega-Subs übernehmen top-10 komplett.
  - `fastapi` × `python`: top-10 = r/funny (67M), r/todayilearned (41M), r/pics (33M), r/videos (26M), r/programming, r/ProgrammerHumor, r/learnprogramming, r/raspberry_pi, r/MachineLearning, r/datascience. r/Python erst auf Rang 14 (1.48M), r/learnpython auf Rang 15, r/FastAPI nicht in top-20.
  - `machine learning` × `machine learning`: r/MachineLearning erst auf Rang 15 (3M subs) — hinter r/science (34M), r/Showerthoughts (34M), r/nba (17M), r/buildapc, r/apple, r/ProgrammerHumor. 0/10 ML-spezifisch in top-10.
  - `rust async tokio` × `rust`: r/rust (Programmiersprache, 405k subs) fehlt komplett in top-20 — von r/gaming (47M), r/mildlyinteresting (25M), r/cars (7M) und Rust-Game-Subs dominiert. r/playrust (Rust-Game, 701k) auf Rang 19.
  - `claude` × `agentic AI`: r/ClaudeAI auf Rang 10 (877k), aber umgeben von r/Futurology (21M), r/technology (20M), r/ChatGPT (11M), r/developersIndia (1.5M), r/cybersecurity (1.4M).
- Subscriber Re-Sort REJECTED. Stattdessen: natives API-Order beibehalten.

Referenz: `dev/subreddit_discovery/02_probe_oberbegriff_top20.py` + `02_probe_oberbegriff_top20_reports/2026-05-27_initial.md`.

## Probe 3 — Oberbegriff + Native Relevance Order

Setup: identisch zu Probe 2, aber KEIN Re-Sort — erste 20 Ergebnisse in Reddit-nativer Reihenfolge.

Findings nach Query:
- `/btw` × `claude`: 8/10 direkt Claude-relevant in top-10 (r/claude #1, r/ClaudeAI #2, r/ClaudeCode #3, r/claudexplorers #4, r/Anthropic #5, r/ClaudeHomies #6, r/ClaudeCowork #7, r/ClaudeAIJailbreak #10). Noise: r/fireemblem #8, r/vibecoding #9. **Signal: HOCH.**
- `context window` × `LLM`: 8/10 LLM-spezifisch in top-10 (r/LLM #1, r/LocalLLM #2, r/LocalLLaMA #4, r/LLMDevs #5). Noise: r/PrivateLLM #3 (1189 subs, no description), r/SEO_LLM #6, r/llm_memory #7. **Signal: HOCH.**
- `machine learning` × `machine learning`: 9/10 ML-spezifisch in top-10 (r/MachineLearning #1, r/MachineLearningJobs #2, r/learnmachinelearning #3, r/MLQuestions #4, r/deeplearning #5, r/MachineLearningAndAI #6, r/ResearchML #7, r/datascience #9, r/FunMachineLearning #10). Noise: r/Futurology #8. **Signal: HOCH.**
- `tshirts socks` × `fashion`: 8/10 fashion-spezifisch (r/fashion #1, r/FashionReps #2, r/femalefashionadvice #4, r/malefashionadvice #5, r/IndianFashionAddicts #6, r/BollywoodFashion #7, r/streetwear #9, r/AltFashion #10). Noise: r/IndianFashion #3 (regional), r/DestinyFashion #8 (Destiny-Game). **Signal: HOCH.**
- `rust async tokio` × `rust`: r/rust (Programmiersprache) #1 (405k). Homonym-Noise persistiert: r/RustConsole (game) #2, r/RustPc (game) #3, r/playrust (game) #4 neben r/learnrust #5, r/rust_gamedev #6. Ca. 3/10 Programmiersprache, 5/10 Rust-Game, 2/10 Other. **Signal: MITTEL — Homonym-Noise unvermeidbar mit Oberbegriff `rust`.**
- `claude` × `agentic AI`: Oberbegriff zu spezifisch/falsch → top-10 = agentic AI Micro-Communities (r/agenticAI 5772 subs, r/Agentic_AI_For_Devs 3084 subs). r/ClaudeAI nicht in top-10. **Oberbegriff-Bug: `agentic AI` liefert Nischen-AI-Agent-Communities, nicht Claude-Communities.**
- `fastapi` × `python`: r/Python #1, r/learnpython #4 — aber r/FastAPI nicht in top-20. r/snakes #8, r/unexpectedMontyPython #10. **Oberbegriff-Bug: `python` bringt Python-Communities, aber nicht das FastAPI-Sub selbst.**

Conclusion: Native Order WINS für Queries wo Oberbegriff = Literal (machine learning, /btw → claude) oder Oberbegriff breit genug ist (LLM, fashion). Oberbegriff-Bug entsteht wenn der Oberbegriff zu weit vom Literal-Query entfernt ist — `claude` als Oberbegriff für `claude` hätte r/claude/#1 geliefert.

Referenz: `dev/subreddit_discovery/03_probe_native_relevance_top20.py` + `03_probe_native_relevance_top20_reports/2026-05-27_initial.md`.

## Architektur-Konklusion

**Zwei Endpoints, kein Subscriber-Re-Sort:**
1. `GET /subreddits/search?q={oberbegriff}&limit=100&raw_json=1` → topic_results in native Reddit-Reihenfolge
2. `GET /api/subreddit_autocomplete_v2?query={oberbegriff[:25]}&limit=10&include_profiles=false&include_over_18=true` → name_results als Safety-Net
3. Dedup by `display_name.lower()`: topic_results in native order zuerst; name_results-unique-additions anhängen
4. Ersten N (default 10) ausgeben
5. Source-Tag pro Item: "topic" | "name" | "both"

`/api/search_reddit_names` DROPPED — kein Subscriber/Description-Metadata, results sind Subset von `/subreddits/search`.

**Oberbegriff-Strategie:** Caller-LLM wählt den engsten Begriff, für den subreddit-Communities existieren. Wenn `r/X` für die Query existiert: `X` selbst als Oberbegriff (nicht broadenen). Nur broadenen wenn kein Community-Name auf die Query mappt (`/btw` → `claude`, `context window` → `LLM`, `tshirts socks` → `fashion`).

Corrected QUERIES_OBERBEGRIFF für Probe 4:
```
claude           → "claude"          (literal — r/claude existiert)
fastapi          → "fastapi"         (literal — r/FastAPI existiert)
/btw             → "claude"          (broaden — kein r/btw)
context window   → "LLM"            (broaden — kein r/context_window)
machine learning → "machine learning" (literal)
rust async tokio → "rust"           (broaden — full phrase zu spezifisch; Homonym-Noise akzeptiert)
tshirts socks    → "fashion"        (broaden — Multi-Concept-Query)
```

Implementation Status: dev-only — `dev/subreddit_discovery/04_final_two_endpoint_dedup.py`. Production Migration nach Pipeline-Validierung (Subreddit-Discovery + Sub-Scoped Content-Search end-to-end).

## Offene Fragen / Nächste Iteration

- Content-Search inside picked subs: wie viele Posts per Query nach Dedup? Liefert die Pipeline ≥10 nützliche Posts per Query end-to-end? — Probe 4 beantwortet das.
- Homonym-Handling für `rust`: sollte das Tool-Description spezifischere Oberbegriffe vorschlagen ("rust programming" statt "rust")? — Entscheidung nach Probe-4-Daten.
- `n_unique_to_name` aus Probe 4 zeigt ob autocomplete_v2 tatsächlich unique Safety-Net-Additions liefert oder ob `/subreddits/search` top-100 bereits alles abdeckt.

## Quellen

- `dev/subreddit_discovery/01_probe_endpoint_compare.py` + `01_probe_endpoint_compare_reports/2026-05-27_initial.md`
- `dev/subreddit_discovery/02_probe_oberbegriff_top20.py` + `02_probe_oberbegriff_top20_reports/2026-05-27_initial.md`
- `dev/subreddit_discovery/03_probe_native_relevance_top20.py` + `03_probe_native_relevance_top20_reports/2026-05-27_initial.md`
- `Reddit_reference: Endpoints.md` (API-Dokumentation der drei Discovery-Endpoints)
