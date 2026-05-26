# Reddit Eval Suite — Initial Scope (2026-05-26)

Erste Session zur Eval-Suite-Konzeption. Methodologie wird von der RAG-Eval-Suite adaptiert. Keine Implementation in dieser Session — reine Scope-Klärung und Tool-Reduktion.

## Vorbild — RAG Eval Suite

Architektur in `decisions/eval01_methodology.md (RAG)` + Prozess in `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)`:

- **Relevance-by-construction** — Queries werden formuliert AUS spezifischen Source-Chunks. Relevanz ist Eingangsdatum, kein Approximationsproblem. Kein LLM-Judge nötig.
- **Ground-Truth-Schema** (RAG) — pro Query: `query`, `type`, `expected_documents`, `expected_chunks: [{document, chunk_index, identifying_quote}]`, `expected_snippets`.
- **Metriken** — `snippet_recall` (Sanity-Check), `Recall@K` chunk-level, `MRR@K`, `NDCG@K` (Primär-Diskriminator), `doc_recall` (Diagnostik).
- **Drift-detector** — vor jedem Eval-Run wird `identifying_quote` als Substring im erwarteten `(collection, document, chunk_index)` verifiziert. Bei Mismatch: Eval bricht ab, kein Silent-Metric-Decay.
- **Anker-Tool** — der Eval-Runner wirft Queries gegen genau EINEN Retrieval-Workflow (search_hybrid). Eine Tool-Pipeline, kontrollierte Varianten via `--override`/`--sweep`.
- **Trade-off explizit** — strikt-konstruktive Definition ist präzisions-orientiert. Andere Chunks mit derselben Information zählen NICHT als relevant, nur der Original-Quell-Chunk. Geeignet für "kommt das System zur erwarteten Source?", nicht für "findet das System alle inhaltlich passenden Stellen".

## Reddit-Übertragung — Konzeptueller Mapping

| RAG-Konzept | Reddit-Äquivalent |
|---|---|
| Source-Dokument (MD) | Reddit-Thread (Post + Comments) |
| Chunk innerhalb Dokument | Einzelner Comment oder Post-Body |
| `chunk_index` | `comment_id` (oder Post-Body als "id=post_id") |
| `identifying_quote` | Wortlaut-Substring aus dem konkreten Comment/Post-Body |
| `expected_documents` | `expected_subreddits` + `expected_post_ids` |
| `expected_chunks` | `expected_targets: [{subreddit, post_id, comment_id?, identifying_quote}]` |

`comment_id?` weil ein Eval-Target sowohl ein Post-Body als auch ein spezifischer Comment sein kann.

## Tool-Reduktions-Diskussion (was bleibt, was fliegt)

**Out — Klasse 4 (Write & Communication) komplett:**

`reply_to_post`, `reply_to_comment`, `delete_comment`, `get_inbox` — Eval-Suite ist read-only Retrieval-Test, keine Write-Aktionen. Inbox ist persönlicher Mailflow, nicht Eval-Material.

**Phasen-Unterscheidung Curation vs Execution (zentral, nicht trivial):**

Hot und Rising sind nicht-reproduzierbar gegen eine Query (Reddit's proprietäre Algorithmen für trending und early-traction). Sie können daher in der **Execution-Phase** kein Anker sein — eine Eval die "rufe `get_hot_posts r/X`" sagt würde nächste Woche ein anderes Ergebnis liefern, das ist nicht messbar.

Aber sie sind essenzielle **Curation-Phase**-Tools: genau weil sie das aktuell-diskutierte oder früh-aufkommende an die Oberfläche bringen, sind sie diejenigen mit denen der Curator interessante Threads ENTDECKT. Ein Thread der via `get_hot_posts` gefunden wird ist erstmal nur eine Discovery-Quelle — danach formuliert der Curator eine Query die diesen Thread VIA ANDERE TOOLS retrieven können sollte. Die Eval misst dann den Retrieval-Weg, nicht die Discovery.

Daraus folgt die saubere Trennung:

- **Curation-Phase (Mensch+Claude als Curator, einmalig beim Bauen der Ground Truth):** alle 10 Read-Tools verwendbar inklusive Hot/Rising/Top/New/Search/User-Listings/get_post_comments. Das Ziel ist Discovery, nicht Reproduzierbarkeit.
- **Execution-Phase (automatisch beim Eval-Run, hundertfach reproduzierbar):** nur die Tools die eine deterministische Antwort auf einen festen Input liefern. Hot/Rising fallen raus weil Zeit-abhängig und algorithmisch black-box. Top und New sind Listing-deterministisch (Score-Ranking bzw. Chronologie), Search-Tools sind Query-deterministisch (gleiche Query → gleiche Reddit-Search-Ranker-Antwort, modulo Reddit-side Updates).

**Curation-Tool-Set (alles):** `search_subreddits`, `search_posts`, `search_subreddit`, `get_hot_posts`, `get_top_posts`, `get_rising_posts`, `get_new_posts`, `get_user_posts`, `get_user_comments`, `get_post_comments`.

**Execution-Anker-Kandidaten:** `search_posts`, `search_subreddit`, `get_top_posts`, `get_new_posts`. Plus `get_post_comments` als Drift-Detection-Tool (kein Anker).

**Curation-Metadaten als Eval-Input:** für jede Query notieren wir nicht nur die Ground Truth, sondern AUCH den Curation-Path — welches Tool habe ich verwendet um den Thread zu finden, mit welchen Args. Diese Information wird später interessant: wenn ein Thread nur via Hot gefunden wurde, ist die Eval-Aufgabe "kann unser Search-Anker diesen Thread mit einer plausiblen Query finden?" eine echte Pipeline-Frage (hat unser Search-Tool das auf dem Schirm?).

**In — semantisch messbar:**

- `get_top_posts` — höchste Upvotes in time_filter (`day`/`week`/`month`/`year`/`all`). Klare Regel: Score-Ranking.
- `get_new_posts` — chronologisch absteigend nach `created_utc`. Klare Regel.

Beide sind Listings ohne Query — sinnvoll für Eval-Targets der Form "der höchstbewertete Post in r/X aus dem letzten Monat über Thema Y" (wobei "über Thema Y" allerdings nicht durch das Tool selbst gefiltert wird — der Eval-Curator wählt die Subreddits so dass das Thema gegeben ist).

**Debatte — Klasse 1 (search_subreddits) und Klasse 2 (post search):**

`search_subreddits` findet COMMUNITIES, die anderen finden POSTS. Output-Domäne unterschiedlich.

- Eval-CURATION-Phase (vor der Eval, beim Erstellen der Ground Truth): `search_subreddits` ist nützlich für die Recherche "in welchem Subreddit gibt es Diskussionen zu Thema Z?" Nicht teil der Eval-Execution.
- Eval-EXECUTION-Phase (während des Eval-Laufs gegen die Queries): `search_subreddits` ist nicht der Retrieval-Test. Wird nicht aufgerufen wenn der Curator bei der GT-Erstellung schon den Subreddit festgelegt hat.

User-Frage offen: ob `search_subreddits` UND `search_posts` als "Discovery-Klasse" zusammengefasst werden — sie sind aber semantisch verschieden (Communities vs. Posts) und werden in verschiedenen Phasen genutzt. Tendenz: separat lassen, beide in Curation-Phase erlaubt, in Execution-Phase nur eine Untermenge.

**In — Query-basierte Suche (für Execution-Phase als möglicher Anker):**

- `search_posts` — globale Reddit-Suche, Query-basiert. Sort: `relevance`/`hot`/`top`/`new`/`comments`.
- `search_subreddit` — Suche innerhalb eines spezifischen Subreddits, sonst identisch zu `search_posts`.

Beide haben `relevance` als Reddit-Search-Algorithmus — auch eine Black-Box (Reddit's interner Search-Ranker), aber im Gegensatz zu `hot`/`rising` ist das Such-Ergebnis WERT-basiert auf einer Query, also reproduzierbar gegen die gleiche Query. Messbar im Sinne von "gibt die Query Post-X bei Rank ≤K zurück?".

**In — Deep-Dive Target:**

- `get_post_comments` — fetcht den vollen Thread inkl. Comment-Tree für eine konkrete `(subreddit, post_id)`. Das ist NICHT Retrieval — das ist die Daten-Inspektion NACH dem Retrieval. Für die Eval-Auswertung gebraucht (Verifikation dass der `identifying_quote` tatsächlich im erwarteten Comment/Post-Body steht, ähnlich zu RAG's Drift-Detector).

**In — User-scoped (Debatte):**

- `get_user_posts`, `get_user_comments` — User-fokussierte Listings. Eval-Use-Case: "der User U hat einen Post über X gemacht" oder "User U's Comment-Style zu Thema Y". Niche im Vergleich zum allgemeinen Post-Retrieval. Tendenz: in Curation-Phase erlaubt, in Execution-Phase nur wenn explizit User-Eval-Klasse existiert.

## Anker-Frage (offen, entscheidet Toolset für Execution)

Welches Tool ist der EINE Retrieval-Workflow analog zum RAG-Anker (search_hybrid)?

Drei Kandidaten je nach Eval-Klasse:

1. **`search_posts` (global) oder `search_subreddit` (scoped)** — wenn die Eval die Form hat "diese Query soll Post-X zurückgeben". Klassischer Retrieval-Test, Output-Ranking gegen `expected_post_ids` messbar.
2. **`get_top_posts` / `get_new_posts`** — wenn die Eval die Form hat "der höchstbewertete (oder neueste) Post in r/X aus Zeitraum T soll Post-X sein". Listing-basierter Test, deterministischer als Search.
3. **Beide parallel** — verschiedene Query-Klassen brauchen verschiedene Tools. Klasse-A-Queries laufen gegen Search, Klasse-B-Queries laufen gegen Listings.

Aktuell unentschieden — wird mit der ersten Charge Beispiel-Queries klar.

## Ground-Truth Schema (Vorschlag, Reddit-Variante)

```json
{
  "query": "Wie löst man X mit Y?",
  "type": "factual",
  "discovery": {
    "tool": "get_hot_posts",
    "args": {"subreddit": "python", "limit": 25},
    "note": "Found while browsing hot — top-rated comment was clear answer"
  },
  "anchor_tool": "search_subreddit",
  "anchor_args": {"subreddit": "python", "query": "X with Y", "sort_by": "relevance", "time_filter": "all"},
  "expected_subreddits": ["python"],
  "expected_post_ids": ["1abc2de"],
  "expected_targets": [
    {
      "subreddit": "python",
      "post_id": "1abc2de",
      "comment_id": "j6kf3xy",
      "identifying_quote": "the cleanest way is to use X.y(z) which handles the edge case"
    }
  ]
}
```

- `discovery` dokumentiert wie der Curator den Thread gefunden hat (Curation-Metadata, nicht Teil der Reproduktions-Logik) — wertvoll für die Frage "hätte unser Execution-Anker das auch ohne den Discovery-Pfad gefunden?".
- `anchor_tool` + `anchor_args` machen den Eval-Test deterministisch reproduzierbar. Anker ist verschieden von Discovery — Discovery darf Hot/Rising sein, Anker nicht.
- `expected_targets` ist die Liste der "konstruktiven Quellen" — was der Curator als Ground Truth festgelegt hat.
- `comment_id` ist optional (None wenn das Target ein Post-Body ist).
- `identifying_quote` ist Wortlaut-Substring für den Drift-Detector.

Mehrere Targets pro Query erlauben (analog zu `expected_chunks` in RAG): wenn die Antwort auf eine Query in mehreren Comments verteilt ist oder in mehreren Threads existiert.

## Trade-off explizit (analog zu RAG)

Strikt-konstruktive Definition: ein anderer Comment der dieselbe Antwort enthält zählt NICHT als Treffer, nur der vom Curator markierte. Das ist präzisions-orientiert ("findet das Tool die konkrete vom Curator vorgesehene Quelle?"), nicht Recall-orientiert auf Inhalts-Ebene ("findet das Tool ALLE relevanten Threads?"). Geeignet für Tool-Pipeline-Eval, nicht für "ist Reddit's Search insgesamt gut".

Für Reddit besonders relevant: dieselbe Frage wird in vielen Subreddits/Threads diskutiert, mit unterschiedlichen Antworten. Strikt-konstruktiv bedeutet wir bewerten "kommt der gewählte Thread vorne raus?" — nicht "deckt das Tool das ganze Diskussions-Spektrum ab?". Bewusste Engung.

## Metriken (Vorschlag, von RAG übernommen)

- `post_recall@K` — analog `doc_recall`, ist `expected_post_ids` in den Top-K-Resultaten?
- `target_recall@K` — analog `chunk-level Recall@K`, sind die `expected_targets` (post_id + comment_id) in Top-K-Resultaten? (Anmerkung: `search_posts`/`search_subreddit` geben Posts zurück, nicht Comments — also reduziert sich `target_recall` auf Post-Level für Search-Tests. Comment-Level wird relevant erst wenn der Anker `get_post_comments` ist.)
- `MRR@K` — Position des ersten `expected_post_id` in Top-K.
- `NDCG@K` — Ranking-Qualität, primär für Sweep-Vergleiche (wenn wir Floor/Ceiling-Sweeps machen).
- `quote_match` (Sanity-Check, analog `snippet_recall`) — ist `identifying_quote` als Substring im erwarteten Post-Body oder Comment-Body?

## Drift-Detector (analog zu RAG)

Vor jedem Eval-Run: für jedes `expected_target` einen `get_post_comments(subreddit, post_id)` machen, prüfen dass `identifying_quote` als Substring im erwarteten Comment-Body (oder Post-Body wenn comment_id None) auftaucht. Wenn nicht: Post wurde editiert/gelöscht, Comment wurde gelöscht, oder Wortlaut hat sich geändert — Eval bricht ab und meldet welche Targets stale sind.

Reddit-spezifische Komplikation: Posts und Comments können von Usern editiert oder gelöscht werden (zeigt sich als `[deleted]` / `[removed]`). Drift-Detector muss damit umgehen — eine deleted-Detection ist wertvolle Eval-Hygiene-Info.

## Floor/Ceiling-Diskussion (deferred)

Nicht jetzt entschieden. Aktuelle Werte (siehe `DOCS.md`, `client.py`):

- Listing-Limits: floor=10, ceiling=100 (MAX_LIMIT)
- search_subreddits: floor=5, ceiling=100
- get_post_comments: floor=25, ceiling=500 (COMMENTS_MAX_LIMIT)
- get_inbox: floor=10, ceiling=100 (INBOX_MAX_LIMIT)
- get_post_comments: DEPTH=5 hardcoded, MIN_SCORE=3 hardcoded

Für Eval-Tuning später. Erstmal mit Defaults arbeiten.

## Offene Fragen

- **Anker-Tool**: search_posts vs. search_subreddit vs. get_top_posts vs. get_new_posts als zentraler Eval-Endpoint. Wahrscheinlich pro Query-Klasse unterschiedlich, also mehrere Eval-Suites? Oder eine Suite mit `anchor_tool` als Per-Query-Feld?
- **Query-Klassen**: factual / opinion / tutorial / debate / user-style — welche Klassen sind in der Reddit-Eval sinnvoll? Müssen alle drauf?
- **Curation-Workflow**: wer/wie produziert die Ground-Truth-Queries? Manuell durch Reading von Threads + Question-Formulation? Vermutlich ja, analog zu RAG's manueller 17-Query-Charge.
- **Scope der Initial-Charge**: 10 Queries? 20? Was ist die richtige Charge-Größe für eine MVP-Eval um Pipeline-Verhalten zu beurteilen?
- **Subreddit-Coverage**: alle 27 ALLOWED_SUBREDDITS abdecken oder nur die die im Eval-Use-Case dominant sind? Tendenz: Curation lenkt sich selbst durch die Query-Auswahl.
- **search_subreddits in Execution**: ja/nein. Wenn ja, eigene Eval-Klasse mit `expected_subreddit_names` als Target. Wenn nein, nur Curation-Tool.
- **Time-filter-Drift**: `get_top_posts month` ist ein gleitendes Fenster. Eval-Reproduzierbarkeit erfordert dass die Antwort innerhalb des Fensters stabil ist — Drift-Detector muss prüfen ob `expected_post_ids` aktuell noch im erwarteten Fenster sind.

## Nächste Schritte

1. Anker-Tool festlegen (oder Multi-Anker-Strategie konkretisieren) auf Basis der ersten Query-Beispiele
2. Erste Charge von 5-10 Beispiel-Queries manuell erstellen, mit GT befüllen — analog RAG's manuellem 17-Query-Set
3. Ground-Truth-Schema (siehe oben) im konkreten JSON validieren — Edge-Cases (deleted comments, multi-thread answers) durchdenken
4. Tool-Reduktion final entscheiden (welche bleiben in Execution-Phase, welche nur Curation)
5. Eval-Runner-Skript-Design (analog `dev/retrieval/A_retrieval_eval.py` in RAG)

Implementation: nichts in dieser Session. Source code stays untouched.

## Quellen

- `decisions/eval01_methodology.md (RAG)` — RAG-Eval-Methodologie IST
- `decisions/OldThemes/eval_suite/methodology_clarification_2026-05-24.md (RAG)` — Methodologie-Prozess
- `decisions/OldThemes/eval_suite/process_2026-05-10.md (RAG)` — Iteration die zur Harness führte
- `dev/retrieval/A_retrieval_eval.py (RAG)` — Eval-Runner-Referenzimplementierung
- `dev/retrieval/queries_test_db.json (RAG)` — Ground-Truth-Schema-Referenz
