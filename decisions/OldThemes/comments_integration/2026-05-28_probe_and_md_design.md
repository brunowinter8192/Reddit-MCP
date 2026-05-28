# Comments Integration — Probe Findings + MD Design (2026-05-28)

## Kontext

Nach Abschluss der `index_subreddits` Production-Migration (Reddit-6l2, gleiche Session) ist Comments-Indexing der nächste Pipeline-Step. Anstatt empirisch zu evaluieren wurde nach erstem Probe-Run pragmatisch entschieden: Bauch-Pick implementieren, Iterationen kommen mit echten Production-Daten.

## Probe — `dev/comments_probe/01_fetch_inspect.py`

### Setup

| Item | Value |
|---|---|
| Test-Set | 35 Posts (alle aus `reddit_posts` Collection nach Run-3) |
| Subs | ClaudeAI 9, ClaudeCode 9, Anthropic 9, claude 8 |
| Endpoint | `GET /r/{sub}/comments/{post_id}.json` |
| Params | `sort=confidence, limit=500, depth=10, raw_json=1` |
| Sleep | 1s zwischen Calls |
| Plus | 1 zusätzlicher `/api/morechildren` Call zur Stub-Expansion |
| Report | `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md` |

### Findings

**Stubs sind faktisch irrelevant.** In 29/35 Posts (83%) entstanden ZERO `kind:"more"` Stubs — ein Call hat alles geliefert. In 6/35 (17%) gab es je 1 Stub. Total hidden-Estimate über alle 35 Posts: **5 Comments** = 0.15% der gesamten Comment-Masse von 3329 fetched.

**Depth-Verteilung stark shallow.** 71.6% aller Comments bei depth 0-1. Max-Depth über alle Posts: 9 (deep nested existieren, sind aber selten und Long-Tail).

**Coverage-Range** (t1_total / num_comments_api): min 50.0% (kleinster Post mit 1/2 Comments — strukturelles Rauschen bei Mini-Posts), max 103.0% (mehr Comments returned als `num_comments` reported — Reddit-Count-Inkonsistenz), median 97.7%.

**morechildren-Expansion vollständig in einem Call.** Test gegen Stub von `r/ClaudeAI/1q3t579`: 3 child IDs geschickt, 3 Comments zurück, 0 nested Stubs. Single-Call reicht für die typische Long-Tail-Expansion.

**Comment-Felder sufficient für MD-Indexing.** Pro `t1` verfügbar: `id, author, score, body, created_utc, depth, parent_id, link_id, permalink, controversiality, gilded, distinguished, stickied, is_submitter`. Reicht für rich MD-Rendering ohne supplementäre Calls.

**Production-Code-Side-Finding.** `src/reddit/get_post_comments.py:130` skippt `more`-Stubs stillschweigend (`if comment.get("kind") != "t1": continue`). Die aktuelle direkte CLI verliert also potentiell Long-Tail-Comments — was für diese Tool's UX (Top-N readable comments) OK ist, aber als Pattern für RAG-Indexing klargestellt sein muss.

## Pragmatik-Pivot

Probe-Daten zeigen: Stubs sind so selten und enthalten so wenige Comments dass die ganze morechildren-Expansion-Architektur unnötig wäre. Statt weiterer Empirie wurde direkt gepickt:

- `sort=top` statt `confidence` (Top-Comments zuerst — Stubs irrelevant)
- `limit=100, depth=3` (statt 500/10 — production-realistisch)
- **Top 10 by Score, depth-agnostisch** (depth 0-2 collectible, top 10 score-sorted)
- KEIN morechildren-Call in Production
- Iterieren wenn echte Daten zeigen dass es nicht reicht

User-Wortlaut: "wir wählen das aus dem bauch und iterieren weiter wenn wir daten haben"

## MD-Format-Iteration

Drei Sample-MDs generiert für Eyeball-Iteration über denselben Post (`r/ClaudeAI/1tbwwel`, 109 Comments, depth 0-5):

### v1 — Flat Top 10 by Score

Header mit voller Post-Metadata (Sub, Author, Score, Comments-Count, Permalink, URL, Created). Comments als nummerierte Liste 1-10 strikt nach Score, depth als Annotation (`### N. u/X (score Y, depth Z, reply to u/W)`).

**Problem:** Reply-Chain nicht sichtbar. Wenn #6 ein depth-0 ist und #9 die Reply darauf, stehen #7 und #8 (andere depth-0 Comments) dazwischen — Tree-Kontext geht verloren.

### v2 — Top 5 Top-Level Threads + alle Replies

Top 5 Threads by Top-Level-Score, jeder vollständig mit allen seinen depth 0-2 Descendants gerendert. Heading-Levels markieren Tiefe (`### depth 0`, `#### ↳ depth 1`, `##### ↳↳ depth 2`).

**Problem:** Verlässt User-Spec ("Top 10 by Score depth-agnostisch"). User wollte Top 10 strikt, nicht 5 Top-Level mit vielen Replies.

### v3 — Top 10 by Score, Tree-Grouped (Final)

Top 10 by Score depth-agnostisch picken. Für jeden depth-0-Pick: render direkt unter ihn alle picked depth-1/2 deren Parent (via `parent_id`) auch in den Top 10 ist. Orphans (picked d1/d2 deren Parent NICHT in Top 10) am Ende in separater `## Standalone replies` Section.

**Plus drastische Metadata-Reduktion:** nur `# Title` als Header, kein `**Post ID:**`, kein Sub, kein Author, kein Score, kein Permalink, kein URL. Subreddit und post_id liegen im Filename (`{sub}__{post_id}.md`). Title bleibt als semantisches Summary-Signal das im Embedding-Space gewollt ist.

**Begründung für Metadata-Reduktion:** RAG-Chunker (`src/rag/chunker.py`) macht Recursive Character Split ohne Markdown-Awareness, ohne Frontmatter-Erkennung, ohne HTML-Comment-Strippung. Metadata kann nicht "im MD aber nicht im Index" leben — alles wandert in Embedding. Dedup-Code liest post_id eh aus Filename, title-hash aus `# Title` Line. Alle anderen Felder sind reine Embedding-Noise.

## Finale Architektur (v3)

### MD-Struktur

```markdown
# {title}

---

{selftext}

---

## Top Comments (10 score-sorted, tree-grouped)

### u/alice (score 102)
First top-level comment body

#### ↳ u/bob (score 87)
Reply to alice

##### ↳↳ u/carol (score 45)
Reply to bob

### u/dave (score 89)
Second top-level comment

---

## Standalone replies (parent not in top 10)

### u/eve (score 30, depth 1)
Orphan reply body
```

### Pipeline-Erweiterung in `index_subreddits.py`

Position: NACH `dedup_f4a()`, VOR `write_new_posts()`. Pro net-new Post:

1. `GET /r/{sub}/comments/{post_id}.json?sort=top&limit=100&depth=3&raw_json=1`
2. Tree-Walk, sammle alle t1 bei depth 0-2 mit (id, parent_id, depth, score, author, body)
3. Top 10 by Score selecten
4. Grouping: depth-0-Picks als Top-Level-Threads, depth-1/2-Picks deren `parent_id` in picked-Set ist nest unter Parent (rekursiv), depth-1/2-Picks deren Parent NICHT in picked-Set als Orphans
5. Within each Group: by Score sortiert
6. Render mit Heading-Levels + `↳`/`↳↳` Markern, plus Orphan-Section am Ende falls vorhanden
7. 1s sleep zwischen Comments-Calls (Politeness)

### Sortier-Algorithmus

```python
top10 = sorted(all_d0_d1_d2, key=score, desc)[:10]
top10_ids = {c.id for c in top10}

depth0_picks = [c for c in top10 if c.depth == 0]
depth0_picks.sort(key=score, desc)

orphans = []
children_of = {}  # parent_id -> [child]

for c in top10:
    if c.depth == 0:
        continue
    if c.parent_id in top10_ids:
        children_of[c.parent_id].append(c)
    else:
        orphans.append(c)

# Render: for each d0 → recurse on picked children (by score within level)
# Then: orphans by score
```

### Vorab-Decisions die nicht mehr verhandelbar sind

- `sort=top` (Production), `limit=100`, `depth=3`
- Top 10 by Score, depth-agnostisch (depth 0-2)
- Comment-Body NICHT truncated (analog Selftext)
- Heading-Level signalisiert Depth visuell
- Metadata-Reduktion: nur Title im MD-Body, Rest im Filename
- KEIN `/api/morechildren` Call in Production (Probe hat gezeigt: irrelevant)
- KEIN Content-Hash Comment-Dedup (Open Question, deferred)

## Pre-Migration Cleanup-Decision

Existierende `reddit_posts` Collection (35 MDs aus Dev-Test-Runs) ist mit altem Metadata-Format und ohne Comments indexiert. Vor erstem Production-Test des neuen Pipelines: **wipen** statt Mixed-State.

```bash
rag-cli delete --collection reddit_posts
rm /Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG/data/documents/reddit_posts/*.md
```

Sind Test-Artifacts ohne Production-Wert, sauberer Restart ist konsistenter als Backfill-Logik nachträglich.

## Latency-Schätzung Production

Basierend auf der `index_subreddits` Baseline (76s Indexing für 17 Posts / 69 Chunks, 02-Probe):

| Stage | Estimate |
|---|---|
| Stage 1 Posts-Fetch (4 Subs × 5) | ~6s |
| Stage 2 Comments-Fetch (17 Posts × 1.5s = 1s sleep + 0.5s call) | ~25s |
| Stage 3 MD-Write (größere MDs mit Comments) | <1s |
| Stage 4 Indexing (~100-150 Chunks statt 69) | ~110-165s |
| Stage 5 Search-Smoke | ~4s |
| **Total Wallclock** | **~145-200s** |

Bleibt klar im Bg-Mode-Akzeptanzbereich (Hook `rewrite_reddit_index_background` greift).

## Source-Inventory dieser Session

- `dev/comments_probe/01_fetch_inspect.py` (491 LOC, ein-Shot-Probe für die 35-Post-Empirik)
- `dev/comments_probe/01_fetch_inspect_reports/2026-05-28_claude_subs.md` (Probe-Report)
- `dev/comments_probe/DOCS.md` (Investigation-Module-Format)
- Sample-MDs ausschließlich in `/tmp/` (nicht committed, dienten nur dem Iteration-Eyeballing)

## Status nach Session

Design ist crystallisiert, Production-Worker-Scope ist mental ready (Pipeline-Position, Code-Patterns, Live-Test-Plan, Decisions-Update-Liste), Dispatch wartet auf nächste Session.

## Quellen

- Reddit_reference Collection: `Endpoints.md` für `/comments/{article}` und `/api/morechildren` Semantik (max 100 children/call, serial-only)
- `src/reddit/get_post_comments.py` für existing Comment-Tree-Walk-Pattern (Production-Tool, bleibt unverändert)
- `dev/meta_tool_probe/02_index_5_per_sub.py` für Fetch+MD-Write+Index Template-Pattern
