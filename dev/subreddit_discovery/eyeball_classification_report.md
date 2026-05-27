# Eyeball Classification Report — Pool-Reduction-Baseline

## Aufgabe

Pro Tupel aus `eyeball_test_suite.md`: die 20 Top-5-Posts (4 Subs × 5) aus `08_layer4_top5_per_sub_reports/` gegen L1/L2 klassifiziert. USEFUL / PARTIAL / GARBAGE. Frage am Ende: wie viele dieser 20 würden wir in einer perfekten Welt indexieren.

## Klassifikations-Rubrik

| Label | Bedeutung |
|---|---|
| USEFUL | Adressiert das L1/L2 substanziell mit Content (Erklärung, Daten, Case-Study, konkrete Anleitung). Würden wir indexieren. |
| PARTIAL | Tangential relevant — gleiche Topic-Area aber anderer Winkel, oder substanziell aber nur kleiner Overlap. Indexieren als "additional context" denkbar, aber nicht core. |
| GARBAGE | Off-topic / Meme / pure Komplain ohne Diagnose / reine Announcement / Image-only / Low-Effort-Frage ohne Antwort. NICHT indexieren. |

Perfect-World-Index-Count = USEFUL. Konservativ. Wenn man PARTIAL mit reinnimmt: höhere Recall, etwas mehr Noise im Index.

---

## Per-Tupel Klassifikation

### Tupel 1 — "claude code workflow tips"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | U | U | U |
| r/ClaudeCode | P (image) | U | U | U | U |
| r/Anthropic | U | G | P | P | P |
| r/claude | G | P | G | G | P |

**Counts:** USEFUL=11, PARTIAL=5, GARBAGE=4. **Index-Count (perfect world): 11.**

Beobachtung: bestes Tupel der Suite — die "workflow tips"-Topic ist heavily covered in den Claude-Subs, viele Long-Form-Posts mit echtem Content. Per-Sub-Variation hoch: r/ClaudeAI/r/ClaudeCode sind Gold-Quellen, r/claude liefert nur Off-Topic.

---

### Tupel 2 — "best claude code skills"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | P (open-question) | U | G | P | U |
| r/ClaudeCode | U | G (image) | P | G | P |
| r/Anthropic | G | G | P | P | G |
| r/claude | U | U ⭐ | G | U | P |

**Counts:** USEFUL=6, PARTIAL=6, GARBAGE=8. **Index-Count: 6.**

Beobachtung: Skills-Topic ist Hype-driven — viele "Drop your best skills"-Open-Threads (low-content), viele off-topic "I use X model" Posts. Echte Curation-Posts sind selten.

---

### Tupel 3 — "claude code LSP"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | P (plugin guide) | G | P | G | U |
| r/ClaudeCode | U ⭐ | G | G | G | G |
| r/Anthropic | U | G | G | G | G |
| r/claude | G | G | G | P | G |

**Counts:** USEFUL=3, PARTIAL=3, GARBAGE=14. **Index-Count: 3.**

Beobachtung: Spezifisch-technische L4 — Reddit liefert wenig Treffer. r/ClaudeCode und r/Anthropic R1 sind die echten Hits, der Rest ist Noise (Plugin-Guides, Token-Posts, MCP-Tools). 70% Garbage.

---

### Tupel 4 — "claude code token usage audit"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U | G | U | P | P |
| r/ClaudeCode | U ⭐ | U | P | U | G |
| r/Anthropic | G | P | G | G | G |
| r/claude | P | G | G | G | G |

**Counts:** USEFUL=5, PARTIAL=4, GARBAGE=11. **Index-Count: 5.**

Beobachtung: Klares Pattern — r/ClaudeCode dominiert für technische Token/Cost-Analysen. r/Anthropic + r/claude sind hier Noise (off-topic structure-Posts, allgemeine Setups).

---

### Tupel 5 — "claude code cache bug"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U | U | G | P | G |
| r/ClaudeCode | U ⭐ | U | U | U | P |
| r/Anthropic | G | U | G | P | G |
| r/claude | U | P | G | G | P |

**Counts:** USEFUL=8, PARTIAL=4, GARBAGE=8. **Index-Count: 8.**

Beobachtung: zweitbestes Tupel. Cache-Bugs sind concrete topic mit echten Forensik-Posts. r/ClaudeCode hat 4/5 USEFUL — der Sub ist Gold für CC-Internals.

---

### Tupel 6 — "claude code extra usage billing"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | P | P | U | P |
| r/ClaudeCode | P | P | G | P | G |
| r/Anthropic | G | G | G | P | P |
| r/claude | G | P | G | G | G |

**Counts:** USEFUL=2, PARTIAL=7, GARBAGE=11. **Index-Count: 2.**

Beobachtung: schlechtester USEFUL-Score. Billing-Probleme erzeugen viele Komplain-Posts ohne Diagnose ("100% usage after first prompt!"). Die wenigen analytischen Posts sind Gold, der Rest ist Frust-Geschrei. PARTIAL-Heavy weil viele "related" Cache-Bug-Posts auftauchen.

---

### Tupel 7 — "claude code cheap model delegate"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | U | U | P |
| r/ClaudeCode | U | P | P | U | G |
| r/Anthropic | G | G | G | G | G |
| r/claude | U | P | G | G | G |

**Counts:** USEFUL=7, PARTIAL=4, GARBAGE=9. **Index-Count: 7.**

Beobachtung: r/Anthropic ist komplett Garbage für diese L4 — der Sub ist mehr Drama/Model-News, keine technischen Multi-Model-Setups. r/ClaudeAI dominiert mit 4/5 USEFUL.

---

### Tupel 8 — "claude code reverse engineering"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | P | U | G |
| r/ClaudeCode | P | G | G | U | G |
| r/Anthropic | U | U | U | U | G |
| r/claude | U | U (dup) | U (dup) | G | G |

**Counts:** USEFUL=11, PARTIAL=2, GARBAGE=7. **Index-Count: 11.**

Beobachtung: bester Tupel zusammen mit T1. RE ist concrete und well-documented topic. r/Anthropic überraschend stark — 4/5 USEFUL (RE-Guides + Skills für Ghidra). Viele Crosspost-Duplikate in r/claude.

---

### Tupel 9 — "claude code legacy code reverse" (MISS)

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | G | P | G | G | G |
| r/ClaudeCode | P | G | G | G | G |
| r/Anthropic | G | G | G | G | G |
| r/claude | G | U | G | P | P |

**Counts:** USEFUL=1, PARTIAL=4, GARBAGE=15. **Index-Count: 1.**

Beobachtung: schlechtestes Tupel, schon weil Gold-Post nicht gefunden. L4 "legacy code reverse" matcht weder Gold-Post-Title noch Body (Post 11 nutzt "30-year-old files" und "bring back to life", nicht "legacy"). Reddit liefert stattdessen generische "vs"-Vergleiche und Off-Topic-Posts. **Diese Tupel-Daten bestätigen: L4-Formulierung ist der entscheidende Hebel — wenn die Wortwahl nicht trifft, ist 75% des Pools Garbage.**

Alternative L4 würden vermutlich besser performen: `claude code rebuild old game`, `claude reconstruct unknown language`, `claude code old codebase migration`.

---

### Tupel 10 — "claude code design judgment"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | G | G | P | G |
| r/ClaudeCode | G | P | G | P | U |
| r/Anthropic | U | G | G | G | G |
| r/claude | P | G | G | G | G |

**Counts:** USEFUL=3, PARTIAL=4, GARBAGE=13. **Index-Count: 3.**

Beobachtung: Meta-Topic (was AI nicht kann) ist underrepresented in Reddit-Discourse — viele "ich vs Claude"-Posts statt Reflexion über Judgment. Die wenigen brauchbaren Posts (Gold-Post + Claude-Design-Erfahrungen) sind isoliert.

---

## Summary

| Tupel | L4 | HIT | USEFUL | PARTIAL | GARBAGE | Index-Count (USEFUL) | Index-Count (USEFUL+PARTIAL) |
|---|---|---|---|---|---|---|---|
| 1 | claude code workflow tips | ✅ R1 | 11 | 5 | 4 | **11** | 16 |
| 2 | best claude code skills | ✅ R2 | 6 | 6 | 8 | **6** | 12 |
| 3 | claude code LSP | ✅ R1 | 3 | 3 | 14 | **3** | 6 |
| 4 | claude code token usage audit | ✅ R1 | 5 | 4 | 11 | **5** | 9 |
| 5 | claude code cache bug | ✅ R1 | 8 | 4 | 8 | **8** | 12 |
| 6 | claude code extra usage billing | ✅ R1 | 2 | 7 | 11 | **2** | 9 |
| 7 | claude code cheap model delegate | ✅ R1 | 7 | 4 | 9 | **7** | 11 |
| 8 | claude code reverse engineering | ✅ R1 | 11 | 2 | 7 | **11** | 13 |
| 9 | claude code legacy code reverse | ❌ MISS | 1 | 4 | 15 | **1** | 5 |
| 10 | claude code design judgment | ✅ R1 | 3 | 4 | 13 | **3** | 7 |
| **Total** | | **9 HIT** | **57** | **43** | **100** | **57 (28.5%)** | **100 (50%)** |

**Spannweite Index-Count:** 1 bis 11 USEFUL Posts pro 20-Post-Pool. **Median: 5.5.** Default-Annahme "Top-10 pro Query" passt zu Mehrheit der Tupel — die Gold-Posts wären drin, die offensichtlichen Garbage-Cases wären draußen.

## Garbage-Patterns (klassifizierbar)

Aus den 100 GARBAGE-Posts: ~5 klare wiederkehrende Patterns. Wenn ein Filter diese Pattern abdeckt, würde der Pool stark sauberer:

| Pattern | Anteil am Garbage | Filter-Signal |
|---|---|---|
| Off-topic but same-sub (Modell-Comparisons, Plan-Change-News, Anthropic-Drama) | ~30% | Title-Pattern (`\bvs\b`, `vs Codex`, `nerfed`, `mythos`, `cooked`, `dumb`, `dropping`) |
| Pure complaints without diagnosis | ~20% | `upvote_ratio < 0.75` AND title-contains complaint-words (`broken`, `scam`, `hit limit`, `gone`) |
| Memes & jokes (image-only posts) | ~15% | Marker `[media: image]` + sehr kurzer Body (< 100 chars) — oder `is_self=False` + Title als Single-Sentence |
| Tangent topics (different tools, unrelated workflows) | ~20% | Schwer mit Pattern zu fassen — hier wäre semantisches Reranking (Embedding-basiert) der robuste Hebel |
| Pure announcements (release notes, model launches without analysis) | ~10% | Title startswith `Introducing` OR title contains version pattern (`v\d+\.\d+`, `\d+\.\d+ released`, `dropped`) + score-heavy body |
| Duplicates / crossposts of gold-posts | ~5% | Title-Hash-Dedup zwischen den 4 Subs (war ja auch eines unserer offenen Themen aus Bead Reddit-e3r) |

## Was die Daten über die Pipeline aussagen

**Reddit-Per-Sub-Relevance ist erstaunlich präzise wenn L4 sauber formuliert ist.** 8/10 Gold-Posts auf Rang 1, der neunte (T2) auf Rang 2. Reddits eigener Algorithmus macht den Hauptjob — wir brauchen primär **kein** Post-Reranking-Heuristik nach Score/Engagement, sondern primär **Filter** für die Garbage-Pattern oben.

**Die Variation zwischen Subs ist gross und Topic-spezifisch.** Pro Tupel sind 1-2 der 4 Subs Gold-Quellen, die anderen 2-3 sind Noise. r/ClaudeCode ist die zuverlässigste Quelle für CC-Internals (cache/token/LSP). r/ClaudeAI ist breit. r/Anthropic ist hauptsächlich Drama/News (Ausnahme T8 RE). r/claude ist heterogen, oft Crossposts. → Idee: per-Topic Sub-Weights, oder einfach "alle 4 Subs aber Reranking nach upvote_ratio + score" als Recall-Boost.

**MISS-Tupel (T9) zeigt: L4-Wortwahl ist der zentrale Hebel.** Wenn L4 nicht im Title/Body des Gold-Posts vorkommt, findet Reddit ihn nicht. Implikation für Production: User-L4 sollte LLM-vorverarbeitet werden zu 2-3 Wording-Varianten, alle laufen lassen, Union ist der Pool.

**Cross-Sub-Duplikate sind real.** T8 hatte 2 Crossposts des Gold-Posts in r/claude (verschiedene post_ids, gleicher Title). Bestätigt die offene Frage aus Bead Reddit-e3r ("Crossposts-Verifikation"). Filter via Title-Hash würde helfen.

## Empfehlung für die nächste Iteration

1. **Reduction-Heuristik bauen** die die obigen Garbage-Pattern abdeckt (Title-Regex + upvote_ratio + image-only-detect + announcement-pattern). Implementieren als optionaler Pre-Filter in `08_layer4_top5_per_sub.py` (oder neue Probe), dann gegen die 200-Post-Klassifikation messen: wieviel Garbage drop ich, wieviel USEFUL/PARTIAL behalte ich.

2. **L4-Wording-Robustness testen** — pro Tupel die alternative L4 aus der Test-Suite laufen lassen, prüfen ob die Misses recovern (insbesondere T9).

3. **Crosspost-Dedup** per Title-Hash zusätzlich zum post_id-Dedup einbauen.

4. **Top-N statt Top-5 testen** — vielleicht sind in Rank 6-10 weitere USEFUL-Posts versteckt die der harte Cap bei 5 weggeschnitten hat. Wenn ja, Top-10 oder Top-15 als Production-Default; wenn nein, Top-5 ist genug.

5. **r/Anthropic für Token/Cache/Billing-Topics rausnehmen oder downweighten** — der Sub liefert für diese Topics fast nur Garbage. Per-Sub-Quote-pro-Topic als Optimierungs-Knob.
