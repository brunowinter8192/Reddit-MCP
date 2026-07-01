# Meta-Tool Probe — Empirische Befunde + Subreddit-Discovery-Pivot (2026-05-26)

Anschluss-Iteration an `2026-05-26_pivot_to_meta_tool.md`. Erste konkrete Probe-Runs des Meta-Tool-Konzepts in `dev/`. Aus den Befunden eine neue Architektur-Richtung: Subreddit-Discovery vor Search statt globale Search.

## Was diese Phase gebaut hat

Drei Probe-Skripte in `dev/api_limits/`:

- `01_probe_payload.py` — pro Tool max-payload pro Call
- `02_probe_search_dedup.py` — search_posts mit allen 5 Sort-Modi, Dedup-Yield-Analyse
- `03_inspect_full_post_body.py` — Single-Post-Inspection, verifiziert dass Reddit-API den vollen selftext liefert

Ein Probe-Skript in `dev/meta_tool_probe/`:

- `01_index_and_search.py` — End-to-End: Fetch → Strip Metadata → MD-pro-Post → workflow.py index-dir → rag-cli search_hybrid

## Befund 1 — Reddit-API liefert volle Bodies (kein extra-Call nötig)

`/search.json` Response enthält pro Post den vollen `selftext` plus ~108 Top-Level-Felder. Die `src/reddit/formatting.py` truncated client-seitig auf 300 Zeichen. Beim getesteten Post `1s2ci4f` ("Claude Code can now /dream") wurden 1330 Zeichen geliefert, davon werden 1030 (77%) vom Formatter unter den Tisch gekippt. Bedeutet: mit 5 search_posts-Calls bekommen wir alle Body-Inhalte von ~400 Posts ohne separaten Deep-Dive.

Verifiziert in `dev/api_limits/03_inspect_full_post_body.py`.

## Befund 2 — search_posts Multi-Mode Dedup-Yield

5 Sort-Modi (relevance / hot / top / new / comments) ergeben ~407 unique Posts pro Query (Yield 62-95% von Theorie-Maximum 500). 8 von 10 Modus-Paaren haben null Overlap — die Modi sind nahezu disjunkt. `relevance` liefert den höchsten Eigenbeitrag (78% unique-to-this-mode), `top` den niedrigsten (61%).

Konsequenz für Fan-out: 5 search_posts-Calls geben breitere Coverage als initial vermutet. Aggregierte Numbers in `dev/api_limits/02_probe_search_dedup_reports/2026-05-26_search_dedup.md`.

## Befund 3 — Indexing-Cost ist der Bottleneck (Per-Query-Index unbrauchbar)

Empirischer Run bei LIMIT=5 (20 unique Posts, 119 Chunks):

| Stage | Dauer |
|---|---|
| 1 — Fetch (5 API-Calls) | 10.7s |
| 2 — Write Markdown | <1s |
| 3 — **Indexing (workflow.py index-dir)** | **128.3s** |
| 4 — Search (search_hybrid) | 3.5s |
| **Total Wallclock** | **~142s** |

Per-Chunk-Rate: **1.08 Sekunden/Chunk**. Hochgerechnet auf LIMIT=100 (~400 Posts × 6 Chunks/Post = ~2400 Chunks): **~43 Minuten Indexing pro Query**. Selbst bei LIMIT=20 (~80 Posts × 6 Chunks ≈ 480 Chunks) noch ~9 Minuten.

Der Bottleneck liegt im Indexing-Stack (Embedding-Modell-Inferenz, Postgres-Inserts) — nicht in Reddit's API. Per-Query-frische-Collection damit für interaktive User-Queries unbrauchbar wie konzipiert.

## Befund 4 — Globale search_posts ist semantisch zu noisy

Bei LIMIT=5 für Query `"context window claude code"` landen 20 Posts im Index, davon nur **5 inhaltlich on-topic** (zwei aus r/ClaudeAI, eines aus r/codex, plus zwei marginal-relevante Tool-Posts). Die restlichen 15 sind off-topic Keyword-Matches:

- r/apolloapp × 3 (Blackout-Story 40KB plus zwei weitere)
- r/apple, r/eurovision, r/PokemonScarletViolet, r/politics (27KB Protest-Post), r/LifeProTips (23KB), r/Music, r/news, r/WorldCup2026Tickets, r/NatureofPredators (sci-fi)
- Ein Uber-COO-Artikel der "AI-Budget-Costs" diskutiert (marginal-tangential)

Reddit's globale Search ranked stark nach Score-of-all-time und ignoriert thematischen Kontext — die größten off-topic Posts (apolloapp 40KB, politics 27KB, LifeProTips 23KB) dominieren das Pool-Volumen massiv. Bei LIMIT=100 wäre der absolute on-topic-Anteil größer (mehr relevante Posts dabei), aber das Signal-Noise-Verhältnis bleibt ungünstig — Reddit's global-search ist konzeptuell nicht das Tool für semantische Topic-Matching.

Beleg in `dev/meta_tool_probe/01_index_and_search_reports/2026-05-26_context_window_claude_code.md` plus der Liste der indexierten MDs unter `RAG/data/documents/reddit_meta_probe/`.

## Architektur-Implikation — Subreddit-Discovery vor Search

Die natürliche Eingrenzung gegen den Noise ist **subreddit-restricted Search**. Dafür sind Subreddits in Reddit's Design konzipiert.

Konkret als Sequenz:

1. **Pro User-Query erst Subreddit-Discovery** — finde die für das Topic relevanten Subreddits. Methodisch entweder via `search_subreddits` (aktuell durch null-subscribers-Crash und unzuverlässige Trefferquote nicht prod-tauglich — siehe `dev/api_limits/01_probe_payload_reports/2026-05-26_max_payload.md`), via kuratierter Domain → Subreddit-Map, oder via dritter Ansatz noch zu konzipieren.
2. **Pro Subreddit-Match angepasste Query** — die Suchquery wird im Kontext des Subreddits adaptiert. Im r/ClaudeCode muss nicht nach "claude" gesucht werden (offensichtlich) — die Query reduziert sich auf den spezifischen Aspekt. Im r/python die Search-Query "context window" allein matcht andere Posts als in r/ClaudeAI dieselbe Query.
3. **Innerhalb relevanter Subreddits dann den Multi-Mode-Fan-out** (`search_subreddit` × 5 Modi oder `get_*_posts` Listings). Drastisch weniger Posts pro Query, drastisch kleinerer Indexing-Job.

Trade-off-Vorteil dieses Ansatzes:

- Bei z.B. 3 relevanten Subreddits × 5 Modi × 100 Limit = 1500 Posts pre-dedup → ~600-900 unique
- Davon erwartbar 80%+ on-topic (vs. ~25% bei globalem Search)
- Indexing reduziert sich auf den thematisch fokussierten Subset

Der kritische Engineering-Schritt für die nächste Session wird **Subreddit-Discovery**. Das ist nicht-trivial weil `search_subreddits` aktuell unzuverlässig ist.

## Probe-Artefakte — Status auf `dev` gemerged

- `dev/api_limits/01_probe_payload.py` + Report
- `dev/api_limits/02_probe_search_dedup.py` + Report
- `dev/api_limits/03_inspect_full_post_body.py`
- `dev/api_limits/DOCS.md`
- `dev/meta_tool_probe/01_index_and_search.py` + Report (LIMIT=5 Lauf)
- `dev/meta_tool_probe/DOCS.md`

Beobachtbares Artefakt-Reststand außerhalb des Repos:

- `RAG/data/documents/reddit_meta_probe/` enthält die 20 MD-Files vom LIMIT=5-Lauf plus residuelle JSON-Sidecars vom abgebrochenen LIMIT=100-Run. Cleanup wenn nicht mehr gebraucht: `rm -rf <pfad>` plus `rag-cli delete --collection reddit_meta_probe`. Nicht-blockierend.

## Offene Fragen für die nächste Session

- **Subreddit-Discovery-Mechanismus**: `search_subreddits` ist via null-subscribers-Crash + unzuverlässiger Trefferquote nicht direkt nutzbar. Alternativen: (a) fixen + nochmal probieren, (b) kuratierte Domain → Subreddit-Map als Initial-MVP, (c) LLM-Klassifikation einer User-Query → Subreddit-Vorschläge.
- **Query-Adaption pro Subreddit**: nach welcher Logik wird die User-Query pro Subreddit angepasst? Manuell-template-basiert (im r/ClaudeCode entferne "claude"), LLM-basiert, oder fest-konfiguriert pro Subreddit?
- **Indexing-Cost-Reduzierung**: parallel zur Subreddit-Discovery — Hypothesen warum 1s/Chunk so teuer ist (Embedding-Modell-Größe / Postgres-Inserts / Sequential vs Batch). Wenn der Stack ohne fundamentale Änderung 200-500ms/Chunk schafft, eröffnet das mittlere LIMIT-Werte (20-40) als praktikabel.
- **Persistente Collection-Strategie als Alternative**: nicht-per-Query indexieren sondern für eine kuratierte Subreddit-Liste einmalig eine persistente RAG-Collection bauen + Daily-Update-Cron. User-Queries gehen dann nur durch RAG-Search (~3s Latenz statt 2-40min). Kein Per-Query-Freshness aber sub-Sekunden-UX.

## Quellen

- `decisions/OldThemes/retrieval01_post_search/2026-05-26_initial_scope.md` — erste Iteration
- `decisions/OldThemes/retrieval01_post_search/2026-05-26_pivot_to_meta_tool.md` — Pivot zu Meta-Tool
- `dev/api_limits/01_probe_payload_reports/2026-05-26_max_payload.md` — Per-Tool Max-Payload-Empirie
- `dev/api_limits/02_probe_search_dedup_reports/2026-05-26_search_dedup.md` — 5-Modi-Yield
- `dev/meta_tool_probe/01_index_and_search_reports/2026-05-26_context_window_claude_code.md` — End-to-End-Lauf
