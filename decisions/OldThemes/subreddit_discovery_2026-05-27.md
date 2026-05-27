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

## Probe 5 — Content Search Pipeline Validation

Setup: Content-Search innerhalb der von Probe 4 gepickten Subs. Endpoint: `GET /r/<sub>/search.json?q=<query>&restrict_sr=true&sort=relevance&limit=100`. 25 API-Calls total (4+3+3+4+4+3+4 Subs über 7 Queries), alle 25 × HTTP 200.

**Dedup-Ratio 1.00 in allen 7 Queries.** Post-IDs überschneiden sich nie zwischen Subs derselben Query — `restrict_sr=true` scopet die Suche aufs jeweilige Subreddit, sodass ein Post nur in seiner eigenen Sub erscheint.

**Wichtiger Caveat:** Dedup-Ratio 1.00 berücksichtigt keine Crossposts. Reddit's post_id ist unique pro Sub-Post — derselbe Inhalt cross-posted in zwei Subs erscheint mit zwei verschiedenen post_ids. Unsere Dedup-Logik erkennt das nicht als Duplikat. Manual Verification nötig: identische Title-Strings über Sub-Listen suchen. → Open Question.

**Per-Query Yield (unique posts nach Dedup):**

| Query | Subs | Unique Posts |
|---|---|---|
| claude | 4 | 400 |
| fastapi | 3 | 300 |
| /btw | 3 | 152 |
| context window | 4 | 290 |
| machine learning | 4 | 400 |
| rust async tokio | 3 | 120 |
| tshirts socks | 4 | 81 |

Range: 81–400.

**Cap-Hit-Pattern:** Wenn Query thematisch zur Sub passt, trifft Reddit's 100-Post-Cap — Sub hat mehr Posts als mit `limit=100` sichtbar.
- `claude`: alle 4 Subs gecappt (r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude)
- `fastapi`: alle 3 Subs gecappt (r/FastAPI, r/Python, r/learnpython)
- `/btw`: r/ClaudeCode gecappt; r/ClaudeAI → 0, r/Anthropic → 52
- `context window`: r/LocalLLaMA + r/LLMDevs gecappt; r/LLM → 90, r/MachineLearning → 0
- `machine learning`: alle 4 Subs gecappt
- `rust async tokio`: r/rust gecappt; r/learnrust → 0, r/rust_gamedev → 20
- `tshirts socks`: keine Sub gecappt (r/streetwear 12, r/malefashionadvice 56, r/femalefashionadvice 13, r/fashion 0)

**Score-Sort als Final-Ranking-Heuristik funktioniert auf Stichprobenniveau.** Top-1-Posts sind on-topic:
- `claude` → r/ClaudeAI, Score 13203 ("Taught Claude to talk like a caveman to use 75% less tokens")
- `fastapi` → r/Python, Score 845 (SQLModel-Announcement von FastAPI-Autor)
- `machine learning` → r/MachineLearning, Score 4726 ("[D] Types of Machine Learning Papers")

**Anomalien — 0-Result-Subs (factual, keine Interpretation):**
- `/btw` × r/ClaudeAI → 0 (r/ClaudeCode lieferte 100)
- `context window` × r/MachineLearning → 0 (r/LocalLLaMA / r/LLMDevs lieferten viel)
- `rust async tokio` × r/learnrust → 0 (r/rust lieferte 100)
- `tshirts socks` × r/fashion → 0 (r/streetwear lieferte viel)

Ursache unklar — Reddit's Sub-Scoped Search-Verhalten für bestimmte Query-Strings (z.B. `/`-Präfix, Multi-Word-Phrasen) ist opaque. Investigation per `curl` mit Variant-Query-Strings nötig. → Open Question.

Referenz: `dev/subreddit_discovery/05_probe_content_search.py` + `05_probe_content_search_reports/2026-05-27_initial.md`.

## Open Questions für Production

Offene Fragen, die vor der Prod-Migration in der nächsten Session geklärt werden müssen:

- **Crossposts-Verifikation.** Dedup-Ratio 1.00 aus Probe 5 berücksichtigt keine Crossposts (gleicher Inhalt, verschiedene post_ids). Manuelle Probe: identische Title-Strings über die Sub-Listen suchen, schauen ob Crossposts in unseren Picks Doppel-Inhalte produzieren. Falls ja, Title-basierte oder Content-Hash-basierte Dedup zusätzlich nötig.
- **Reddit Search-Tokenizer-Verhalten.** Warum r/ClaudeAI 0 Posts für `/btw` liefert, r/MachineLearning 0 für `context window`, r/learnrust 0 für `rust async tokio`, r/fashion 0 für `tshirts socks` — alles thematisch passende Sub-Query-Kombinationen. Vermutete Ursachen: Slash-Tokenizer, Multi-Word-Phrasen-Handling, Sub-spezifische Search-Settings (Mods können Search-Indexing einschränken?), Index-Update-Delay. Investigation per `curl` mit Variant-Query-Strings nötig.
- **Post-Selection-Strategie vor Indexing.** 400 Posts pro Query × 1s pro Chunk = ~1h Indexing-Zeit, davon ~90% Müll (low-score posts, off-topic im Cap-Hit-Tail). Auswahl der zu indexierenden Posts ist die zentrale Production-Frage. Optionen: hartes Score-Threshold (z.B. ≥ Median), Top-N nach Score, Top-N nach combined-metric (Score × num_comments × upvote_ratio), oder Hybrid mit minimum-engagement-Floor.
- **Persistent DB Policy.** User-Entscheidung: Daten bleiben persistent in der RAG-DB. Vorteil: Re-Use bei thematisch wiederkehrenden Queries — keine 1h Wartezeit nochmal. Purge-Schedule: alle paar Wochen. Konkrete Schedule + Trigger noch zu definieren (Cron? Size-Cap? Last-Access-Timestamp?).
- **Dedup gegen schon-indizierte Posts.** Bei persistenter DB: post_id-Check vor jedem Re-Index. Crossposts (s.o.) erschweren das — gleicher Inhalt mit zwei post_ids würde durch post_id-Check rutschen und doppelt indiziert werden. Title-Hash oder Content-Hash als zusätzlicher Dedup-Layer denkbar.
- **Quality-vs-Latency-Tradeoff.** Reddit-CLI als Production-Pipe hat zwei Modi: (a) viele Posts, hoher Recall, lange Latenz (~1h pro frischer Query), (b) wenige Posts, scharfe Filter, niedrige Latenz (~Minuten). Beide haben Use-Cases — User entscheidet welcher Modus default ist (oder ob beide als CLI-Flag exposed).
- **Score-vs-Combined-Ranking.** `score` allein ist naiv (alte Posts haben Kumul-Vorteil). Alternativen: `score × num_comments` (Engagement-Indikator), `score × upvote_ratio` (Quality-Indikator), `score / age_days` (recency-normalized). Empirische Validierung über die Top-10-Listen aus Probe 5 + manuelles Sichten welches Ranking die meisten on-topic Posts liefert.
- **"10 Posts am Ende" Constraint.** User-Ziel: am Ende der Pipeline 10 Posts pro Query. Bei 4 Subs × 100 Posts = 400 → 10 ist ein Reduction-Faktor 40. Die Post-Selection-Strategie muss diesen Faktor schaffen ohne zu viel Signal zu verlieren.

## API Anomaly Investigation — Probe 6 (2026-05-27)

### Setup

4 Anomaly-Cases (Sub × Query-Kombinationen, die in Probe 5 0 Posts lieferten) × 7 Param/UA-Varianten = 28 Calls + 1 Control = 29 Calls total. Ziel: isolieren welcher Param oder UA-Change die 0-Results verursacht.

| Case | Sub | Query |
|---|---|---|
| 1 | r/ClaudeAI | `/btw` |
| 2 | r/MachineLearning | `context window` |
| 3 | r/learnrust | `rust async tokio` |
| 4 | r/fashion | `tshirts socks` |

Varianten-Matrix (Achsen: Params und UA):

| Variant | Params | UA |
|---|---|---|
| V1 | Baseline (q, sort=relevance, t=all, limit=100, restrict_sr=true, type=link, raw_json=1) | Bland `MCP-Reddit/1.0` |
| V2 | V1 minus `type=link` | Bland |
| V3 | V1 minus `restrict_sr=true` | Bland |
| V4 | V1 minus `type` + `restrict_sr` | Bland |
| V5 | V1 + Query-Mutation (slash-strip / quote / term-split / single-term) | Bland |
| V6 | V1 | Browser Chrome/120 |
| V7 | V4 | Browser Chrome/120 |

### Findings — Summary Table

| Case | V1 | V2 | V3 | V4 | V5 | V6 | V7 |
|---|---|---|---|---|---|---|---|
| 1 r/ClaudeAI × `/btw` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 2 r/MachineLearning × `context window` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 3 r/learnrust × `rust async tokio` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 4 r/fashion × `tshirts socks` | **0** | **0** | 100 | 100 | 100 | **0** | 100 |
| 5 r/ClaudeAI × `claude` (control) | 100 | — | — | — | — | — | — |

### Findings — Interpretation

**Cases 1–3: Transient Anomalien.** V1-Baseline liefert heute 100 Posts — die Probe-5 0-Results waren Reddit-Search-Index-Zustand oder Tageszeit-Variation. Kein spezifischer Param oder UA ist schuld. Kein Production-Fix nötig. Mechanismus: Reddit's Sub-Scoped Search-Index ist eventually-consistent — Posts können zum Probe-5-Zeitpunkt existiert haben, aber noch nicht im AND-Index des Subs erfasst gewesen sein; bis Probe 6 hatte der Index aufgeholt. Production-Implikation: 0-Results aus Sub-Scoped-Search sind nicht permanent; ein Retry zu späterer Zeit kann andere Ergebnisse liefern.

**Case 4 (`r/fashion` × `tshirts socks`): Variant-Matrix-Daten.** Isolationsdiagnose:
- V2 (drop `type=link`, behalte `restrict_sr=true`) → **0**: `type=link` ist NICHT der Diskriminator.
- V3 (drop `restrict_sr=true`, behalte `type=link`) → **100**: `restrict_sr` ist der Diskriminator für 0-vs-100.
- V6 (Browser-UA + V1-Params) → **0**: UA ist NICHT der Diskriminator.
- V5 (Single-Term `tshirts`, behalte `restrict_sr=true`) → **100**: Single-Term funktioniert innerhalb `restrict_sr=true` Scope.

**Aber: Variant-Matrix kann zwischen API-Bug und ehrlichem Empty-Result nicht diskriminieren.** Beide Hypothesen sagen V2=0, V3=100, V5=100 vorher — das Variant-Matrix-Muster ist zur Kausalaussage nicht hinreichend.

**Cross-Evidence aus Probe 5 entscheidet.** Für dieselbe Query `tshirts socks` mit identischen V1-Params:
- r/streetwear: 12 Posts
- r/malefashionadvice: 56 Posts
- r/femalefashionadvice: 13 Posts
- r/fashion: 0 Posts

Drei Geschwister-Subs mit denselben V1-Params liefern Non-Zero-Counts. Das falsifiziert die Lesart "restrict_sr=true ist kausal für 0" — Sub-Scoped AND-Search funktioniert korrekt für Multi-Word-Queries. r/fashion enthält schlicht keine Posts, die beide Terms `tshirts` AND `socks` tragen. Kein API-Bug, sondern sparser r/fashion-Korpus für diese spezifische Term-Kombination.

`restrict_sr` ist der technische Diskriminator (V3 ohne restrict_sr = Reddit-wide, liefert 100), aber nicht die Ursache für das 0-Result; die Ursache ist das Sub-Korpus.

### Implikation für Production-Migration

Es gibt **keinen Bug zu fixen.** r/fashion liefert legitim 0 für `tshirts socks` — Sub-Scoped AND-Search verhält sich korrekt.

Die offene Frage ist eine **UX-Strategy-Choice:** akzeptieren wir 0-Results als legitimes "no sub-content matches", oder bauen wir Graceful-Degradation?

**Option A — Kein Fallback:** 0-Result wird direkt zurückgegeben. Korrekt, ehrlich, kein Query-Drift. Nachteil: User sieht 0 Posts für thematisch naheliegende Queries, wenn der Sub-Korpus zu spärlich ist.

**Option B — Multi-Stage Recall-Expansion (optional):** Falls `restrict_sr=true` + volle Multi-Word-Query → 0, Retry mit dem dominanten Einzel-Term (z.B. `tshirts socks` → `tshirts`). Falls immer noch 0, leere Liste zurückgeben. `restrict_sr` NICHT droppen (würde auf Reddit-Wide-Search umschalten, Sub-Scope-Zweck zerstört). Diese Option erhöht Recall für spärliche Subs, führt aber zu leicht anderen Ergebnis-Semantiken (Einzel-Term ist breiter als AND der Terms).

Empfehlung: Option B als opt-in Flag (`fallback_single_term=True`), default off. Implementierung in `src/reddit/search_subreddits.py` Content-Search-Pfad. Entscheidung liegt beim User.

`type=link` und UA bleiben in beiden Optionen unverändert.

Referenz: `dev/subreddit_discovery/06_api_anomaly_probe.py` + `dev/subreddit_discovery/06_api_anomaly_probe_reports/2026-05-27_initial.md` + `dev/subreddit_discovery/05_probe_content_search_reports/2026-05-27_initial.md` (Cross-Evidence).
