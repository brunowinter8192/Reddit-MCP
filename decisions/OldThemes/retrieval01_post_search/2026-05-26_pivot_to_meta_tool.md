# Reddit Eval — Pivot zu Meta-Tool + RAG-Eval (2026-05-26, gleiche Session)

Anschluss-Iteration an `2026-05-26_initial_scope.md`. Das erste File hat versucht eine Reddit-native Eval-Methodologie zu konstruieren (post_recall@K, target_recall@K, eigenes Schema). Während der Diskussion ist klar geworden, dass das nicht der richtige Ansatz ist. Diese File hält den Pivot fest.

## Was den Pivot ausgelöst hat

Zwei Erkenntnisse aus der ersten Iteration:

1. **Reddit-Informationslandschaft ist offen und mehrdeutig.** RAG-Eval funktioniert weil das Universum geschlossen ist (250 Chunks, jede Frage stammt aus genau einem Chunk, strict-construction-Relevanz). Reddit-Universum ist offen — zur selben Frage existieren viele Threads mit unterschiedlichem Informationsgehalt, kein "richtiger" Thread. Strict-construction wird artifiziell.
2. **Die Tool-Pipeline ist gleichzeitig Eval-Subject und Curation-Mechanismus.** Wenn der Curator mit `search_subreddit` einen Thread findet und der Eval-Anker dann auch `search_subreddit` ist, evaluieren wir das Tool gegen sich selbst — circular. Bei RAG ist das Problem milder weil die Eval-Pipeline (search_hybrid) und die Curator-Tools (manuelles Lesen der MDs) verschieden sind.

Plus pragmatisch: Reddit-Threads sind kurz, das Signal verteilt sich über viele Threads, einzelner Tool-Call hat hohe Varianz. Ein einzelner Tool-Test ist nicht repräsentativ für was ein User WIRKLICH braucht (er will Informationen, nicht spezifische Posts).

## Neue Richtung — Reddit ist Daten-Akquise, Eval bleibt in RAG

User-facing soll EIN Tool sein: `reddit-cli ask "<frage>"`. Intern macht es einen Fan-out auf das existierende Reddit-Toolset und kippt alle Ergebnisse in eine RAG-Collection. Die eigentliche Antwort kommt dann aus einer RAG-Search gegen diese frisch aufgebaute Collection.

Das bedeutet die Reddit-Eval-Frage ist überflüssig. Wir messen nicht mehr "findet `search_subreddit` Post X bei Rang K". Wir messen "enthält die Top-K-RAG-Antwort den `identifying_quote`?" — und das ist exakt die RAG-Eval-Methodologie (siehe `decisions/eval01_methodology.md (RAG)`), nicht eine neue Reddit-Methodologie.

## Architektur — Meta-Tool `reddit-cli ask`

Schichten pro Anfrage:

**1. Subreddit-Auswahl.** Drei Stufen, in Reihenfolge: explizit per `--subreddits a,b,c` Flag, sonst Config-Default für eine Domain ("claude" → claudeai/claudecode/anthropic), sonst `search_subreddits <frage> --limit 5` und Top-3 davon nach Subscriber + Aktivität nehmen.

**2. Fan-out-Fetch.** Pro ausgewähltem Subreddit parallel die vier Listing-Tools: `get_top_posts`, `get_hot_posts`, `get_rising_posts`, `get_new_posts`, jeweils Limit 20. Plus optional `search_subreddit` mit der User-Query als zusätzlicher Branch. Dedup über post_id beim Aggregieren.

**3. Post-Filter.** Aus den ~80-100 Posts (3 Subreddits × 4 Listings × 20, mit Dedup ~30-50) die Schwachen rausfiltern: Score-Schwelle (z.B. ≥3), Mindest-Comment-Count (≥5), keine reinen Image/Video-Posts wenn die Query technisch ist (URL-Filter auf `i.redd.it`, `v.redd.it`, `imgur.com`). Übrig bleiben 15-25 ernsthafte Kandidaten.

**4. Deep-Dive auf Comments.** Für die gefilterten Posts parallel `get_post_comments` mit `filter_spam=True`, `min_length=80`, Depth-Cap auf 3 (nicht 5 — DEPTH ist aktuell hartcodiert in `get_post_comments.py`, das Meta-Tool muss das umgehen oder die Konstante muss konfigurierbar werden).

**5. Aggregation.** Alles in ein strukturiertes Markdown:
- Pro Post: Header-Block (subreddit, score, post_id, author, created_utc, URL), dann Body, dann nummerierte Comment-Liste flach (mit "Replying to X" Prefix bei nested Replies).
- File-Größe geschätzt 50-200 KB Plain-Text je nach Subreddit-Aktivität.

**6. Index in ephemerer RAG-Collection.** Schreibe das MD in eine `reddit_query_<hash>` Collection (oder dauerhaft `reddit_scratch` die pro Query überschrieben wird). RAG-Indexing erzeugt dense + sparse Embeddings.

**7. RAG-Search.** Die ursprüngliche User-Query gegen die frische Collection, Top-K mit Rerank (`search_hybrid` Workflow aus dem RAG-Projekt). Output ist die Liste von Chunks mit Score und Provenance (welcher Reddit-Post, welcher Comment).

## API-Call-Budget pro Query

| Schritt | Calls | Time-Anteil |
|---|---|---|
| `search_subreddits` (optional) | 1 | <1s |
| Fan-out 4 Listings × N Subreddits | 4N (z.B. N=3 → 12) | parallel, ~3-5s |
| `get_post_comments` × M Filter-Survivors | M (z.B. 15-20) | parallel, ~5-8s |
| **Reddit-API total** | **~30-35 Calls** | **~10-15s wallclock** |
| Markdown-Aggregation | 0 | <1s |
| RAG-Indexing (dense + sparse + storage) | — | ~10-25s je nach Größe |
| RAG-Search mit Rerank | — | ~2-3s |
| **End-to-End** | — | **~25-45s** |

Bei Reddit's ~60 Calls/min Budget mit unserem sauberen User-Agent passt ein Query-Batch komfortabel rein. Parallele Calls über Python `asyncio` (das Pattern ist bereits in `cli.py` etabliert für Write-Workflows). Sequential würde ~30-40s nur für die Reddit-Calls bedeuten — parallel kommt das auf 10-15s runter, was das Reddit-Latenz-Bottleneck praktisch eliminiert.

## Latenz-Erwartung (User-facing)

**25-45 Sekunden End-to-End**. Das ist die kritische Charakterisierung: das Tool ist NICHT für interaktive Echtzeit-Fragen, es ist für Recherche-Queries wo der User bereit ist 30-60 Sekunden zu warten für eine konsolidierte Antwort. Vergleich zu manueller Reddit-Recherche (User browst selbst 5+ Threads): dort sind 15+ Minuten realistisch. 30-60s ist also massive Time-Savings, nur nicht Sub-Sekunden.

Implementierungs-Implikation: das Tool gibt während der Latenz Fortschritts-Output ("Subreddits ausgewählt: …", "Fetching 12 listings…", "Deep-diving 18 posts…", "Indexing 142 KB…", "Searching…"), damit der User sieht dass etwas passiert und nicht denkt der Prozess hängt.

## Was sich am Reddit-Toolset ändert (oder eben nicht)

Die existierenden 14 CLI-Workflows bleiben als interne Building-Blocks erhalten. Sie sind die Substrate des Meta-Tools. User-facing bekommt das Projekt aber EIN primäres Tool (`reddit-cli ask`), die anderen 13 bleiben für manuelles Exploration verfügbar aber nicht-promotet im Skill.

Hot/Rising sind nicht mehr "raus" — sie sind Fan-out-Quellen die zur Diversitäts des Indexes beitragen. Ihre nicht-Reproduzierbarkeit ist unproblematisch weil das Meta-Tool die Reproduzierbarkeit auf den RAG-Search-Layer verlagert (gleicher Index → gleiche Query → gleiches Ranking, Index-Drift wird durch zeitnahe Re-Indizierung kontrolliert).

Drei kleine Code-Anpassungen die später nötig sein werden (nicht diese Session):
- `DEPTH = 5` in `get_post_comments.py` muss konfigurierbar werden (per arg im Workflow), damit das Meta-Tool DEPTH=3 nutzen kann.
- `MIN_SCORE = 3` ebenfalls — vielleicht für Meta-Tool höher (5-10).
- Möglicherweise ein neues internes Modul `src/reddit/orchestration.py` mit dem `ask_workflow()` das das Fan-out + Aggregation orchestriert. Plus ein neuer CLI-Subcommand `ask`. Plus eine Schnittstelle zum RAG-System (vermutlich via `rag-cli` Subprocess-Call oder direkter Import wenn beide Repos lokal sind).

## Eval-Methodologie ist erledigt

Wir lehnen uns vollständig an `decisions/eval01_methodology.md (RAG)` an. Konkret:

- **Ground Truth Schema**: identisch zu RAG's `expected_chunks` Schema, nur dass die Source kein PDF sondern eine Reddit-Markdown-Aggregation ist. `expected_chunks: [{document: "reddit_query_<hash>.md", chunk_index: N, identifying_quote: "..."}]`. Reddit-spezifisch: das Aggregations-MD entsteht zur Eval-Run-Time aus der frischen Fan-out-Fetch.
- **Curation**: Curator stellt eine Frage, lässt das Meta-Tool einmal manuell laufen, identifiziert in der MD welche Chunks die "richtige" Antwort enthalten, notiert die als Ground-Truth. Strict-construction wird wieder anwendbar weil die Source jetzt die VOM CURATOR GEWÄHLTE Fan-out-Sammlung ist, nicht "alle Reddit-Threads über X".
- **Metriken**: `snippet_recall` (Primär — enthält Top-K den `identifying_quote`?), `Recall@K` chunk-level, `NDCG@K`, `doc_recall` (auf Post-Ebene als Diagnostik: kam der erwartete Post überhaupt aus dem Fan-out raus?).
- **Drift-Detector**: vor jedem Eval-Run wird die Fan-out-Sammlung neu erzeugt und der `identifying_quote` muss als Substring in den frischen Chunks bestehen. Wenn nicht: entweder Reddit hat den Post/Comment gelöscht/editiert (handhabbar als "Target stale, refresh") oder das Fan-out-Pattern hat sich verändert (handhabbar als "Sample geändert, neue Targets nötig").

Reddit-spezifische Drift-Quelle die in RAG nicht existiert: **Reddit-Search-Ranking ist nicht deterministisch über lange Zeit**. Heute liefert `get_top_posts month --limit 20` für r/X eine Liste, in 4 Wochen eine andere weil das month-Fenster wandert. Damit unsere Eval-Targets stabil bleiben, müssen wir entweder (a) periodisch re-kuratieren (alle ~2-4 Wochen einen Refresh-Lauf der Ground-Truth), (b) per-target-Time-Anchor festhalten (z.B. "diese Eval-Charge wurde an Datum D kuratiert, Posts älter als D-Δ akzeptieren wir, neuere ignorieren wir beim Eval-Run") oder (c) auf zeit-stabile Targets fokussieren (`get_top_posts --time-filter year` statt `month`).

Aktuelle Tendenz: (a) — periodisches Re-Kurieren, alle 4 Wochen. Aufwendiger aber simpel und ehrlich, kein Eval-Drift-Magic.

## Offene Implementierungs-Entscheidungen

Für eine spätere Session, nicht diese:

- **Tmp-Collection-Lifecycle.** Pro Query frische Collection oder eine wachsende mit Dedup über post_id. MVP: frisch pro Query, einfach zu reasonen über. Optimierung später wenn Latenz oder Storage-Kosten Sorgen machen.
- **Aggregations-MD-Format.** Welche Metadaten als Header pro Post, wie Comment-Hierarchie repräsentieren (flat vs indented), wie Comment-IDs preservieren damit der RAG-Search-Output rückverlinkbar ist auf die Original-Reddit-URLs.
- **RAG-Index-Parameter für Reddit-Content.** Chunk-Size und Overlap müssen anders sein als für Wissenschaftspaper. Reddit-Comments sind oft <500 Chars, akademische Paper haben dichten Fließtext. Vorschlag: Chunk-Size 384, Overlap 64. Aber das ist evidence-gated, brauchen einen kleinen Sweep wenn das Meta-Tool steht.
- **Rerank ja/nein für Reddit-Content.** Der Rerank-Layer ist für akademische Domäne kalibriert. Bei Reddit könnte er anders performen. MVP: erstmal mit Rerank wie für andere Collections, Eval zeigt ob das hilft.
- **Output-Format.** Was sieht der User am Ende? Liste der Top-K-Chunks mit Permalink-zurück-zu-Reddit (deterministic, RAG-Search-Output direkt), oder eine Sonnet-synthetisierte Zusammenfassung mit Zitaten? MVP wäre (1) deterministisch — saubere Eval-Anbindung, einfach zu debuggen, Sonnet-Layer obendrauf kann später kommen wenn der Bedarf da ist.

## Was diese Session damit erledigt hat

OldThemes-Iteration zur Eval-Suite ist abgeschlossen. Die Direction steht. Implementation wird eine eigene Session (oder mehrere) — dev/ Probe-Pattern wahrscheinlich der richtige Einstieg, src/ wird erst angefasst wenn das dev/ Probe-Tool empirisch zeigt dass es funktioniert.

Für die nächste Eval-Session (wann auch immer): erstmal eine dev/-Probe-Implementation des `ask`-Workflows (Fan-out + Aggregation), mit Hardcoded-Subreddit-Set für einen Test-Domain (z.B. Claude/AI-Tools), gegen die Beispiel-Frage `"Was macht /btw command in Claude Code?"` aus der ersten Iteration. Wenn die Aggregation den Original-Target-Post (`1tfjja8` mit dem identifying_quote zum `/btw`) einsammelt, ist das Architektur-Konzept validiert. Dann RAG-Indexing-Layer dran, dann erst die größere Eval-Suite mit 10-20 kuratierte Queries.

## Quellen

- `decisions/OldThemes/retrieval01_post_search/2026-05-26_initial_scope.md` (erste Iteration, vorausgehend zu diesem Pivot)
- `decisions/eval01_methodology.md (RAG)` — Eval-Methodologie die wir 1:1 übernehmen
- `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)` — Relevance-by-construction Argumentation
