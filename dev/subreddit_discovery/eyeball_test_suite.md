# Eyeball Test Suite — 4-Layer Information-Need Tupel

## Zweck

Bottom-up konstruierte Test-Suite für die Intra-Sub-Content-Search. Jedes Tupel beschreibt einen realistischen Information-Need (Layer 1–4) plus den Gold-Post, der diesen Need beantwortet. Die Suite ist die Ground-Truth für die Pool-Reduction-Heuristik: ein guter Filter erhält die Gold-Posts, ein schlechter Filter verliert sie.

## Methodologie

Reverse-engineered aus `dev/subreddit_discovery/07_pool_dump_for_eyeball_reports/claude_2026-05-27.md` (320 Posts nach Body-Filter, gepickte Subs: r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude). Posts ausgewählt nach: substantielle Information, klare Problem-Antwort-Beziehung, diverse Problemtypen. Memes/Witze/reine Announcements explizit ausgeschlossen.

## 4-Layer-Modell

| Layer | Inhalt | Beispiel |
|---|---|---|
| L1 | Konkretes Problem des Users | "Mein Frontend sieht scheiße aus" |
| L2 | Frage die der User beantwortet haben will | "Gibt es CC-Möglichkeiten die ich nicht nutze als Frontend-Dev?" |
| L3 | Sub-Discovery-Query (Layer-3-trivial, schon validiert) | "claude" |
| L4 | Intra-Sub-Search-Query (was der User in die Search-Box tippt) | "frontend design" |

Discovery-Query (L3) ist in allen Tupeln dieser Suite `claude`, weil das User-Tool ist. Discovered Subs (immer dieselben für diese Suite): `r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude`.

---

## Tupel 1 — Workflow-Strukturierung

| | |
|---|---|
| **L1** | Ich nutze CC seit Wochen aber meine Workflows sind ad-hoc, ich verliere mich in der Komplexität und kriege nicht die Output-Qualität die ich sehe wenn andere CC zeigen. |
| **L2** | Wie strukturiere ich einen ernsthaft produktiven CC-Workflow mit Hooks, Skills, Agents und CLAUDE.md? |
| **L3** | claude |
| **L4** | `claude code workflow tips` *(alternativ: `claude code setup hooks skills`)* |
| **Gold** | Post 38 — "Claude Code is a Beast – Tips from 6 Months of Hardcore Use" (r/ClaudeAI, score=2313, 6 Monate Erfahrung, kompletter Setup mit Hooks, Skills-Auto-Activation, Agents, GH-Repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1oivjvm/) |
| **Validation** | Pending |

## Tupel 2 — Skills-Auswahl

| | |
|---|---|
| **L1** | Es gibt Tausende von CC Skills und die meisten machen meinen Output schlechter statt besser. |
| **L2** | Welche CC Skills lohnen sich tatsächlich zu installieren? |
| **L3** | claude |
| **L4** | `best claude code skills` *(alternativ: `worth installing skills`)* |
| **Gold** | Post 95 — "The Claude Code skills actually worth installing right now (March 2026)" (r/claude, score=1169, kuratierte Liste von 7 Skills mit Begründung und Anti-Pattern-Notes) — [permalink](https://reddit.com/r/claude/comments/1s51b5u/) |
| **Validation** | Pending |

## Tupel 3 — Code-Navigation-Performance

| | |
|---|---|
| **L1** | CC braucht 30-60 Sekunden um eine Funktion zu finden und nimmt oft den falschen Treffer (matched auf Comment statt auf Definition). |
| **L2** | Kann ich CC's Code-Navigation beschleunigen und präziser machen? |
| **L3** | claude |
| **L4** | `claude code LSP` *(alternativ: `enable language server`)* |
| **Gold** | Post 116 — "Enable LSP in Claude Code: code navigation goes from 30-60s to 50ms with exact results" (r/ClaudeCode, score=888, exaktes Setup mit `ENABLE_LSP_TOOL`-Flag, 11-Languages-Guide-Link) — [permalink](https://reddit.com/r/ClaudeCode/comments/1rh5pcm/) |
| **Validation** | Pending |

## Tupel 4 — Token-Verschwendung debuggen

| | |
|---|---|
| **L1** | Ich brenne durch mein CC-Quota (Pro/Max) viel schneller als erwartet und weiß nicht wo die Token hingehen. |
| **L2** | Wie analysiere ich systematisch wo CC meine Token verschwendet? |
| **L3** | claude |
| **L4** | `claude code token usage audit` *(alternativ: `claude code waste detection`)* |
| **Gold** | Post 159 — "anthropic isn't the only reason you're hitting claude code limits. i did audit of 926 sessions and found a lot of the waste was on my side" (r/ClaudeCode, score=551, baut Token-Auditor + Dashboard, identifiziert Cache-Cliffs/Tool-Schema-Bloat/redundante Reads, ENABLE_TOOL_SEARCH-Tip mit konkretem Setting) — [permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/) |
| **Validation** | Pending |

## Tupel 5 — Stille Kostenbugs

| | |
|---|---|
| **L1** | Meine CC-API-Rechnung ist plötzlich 10-20x höher als vorher obwohl mein Usage-Pattern gleich geblieben ist. |
| **L2** | Gibt es bekannte Bugs in CC die das Prompt-Caching brechen? |
| **L3** | claude |
| **L4** | `claude code cache bug` *(alternativ: `claude code cost inflation`)* |
| **Gold** | Post 105 — "PSA: Claude Code has two cache bugs that can silently 10-20x your API costs — here's the root cause and workarounds" (r/ClaudeCode, score=1000, Reverse-Engineering der Binary mit Ghidra+MITM, zwei spezifische Bugs mit GH-Issue-Nummern + Workarounds) — [permalink](https://reddit.com/r/ClaudeCode/comments/1s7mitf/) |
| **Validation** | Pending |

## Tupel 6 — Billing-Routing-Anomalien

| | |
|---|---|
| **L1** | Mein Max-Plan zeigt 86%+ Restquota an, aber CC meldet "out of extra usage" — ich werde irgendwie auf API-Billing umgeroutet ohne zu wissen warum. |
| **L2** | Welche obskuren Trigger können dazu führen dass CC mein Subscription-Plan umgeht? |
| **L3** | claude |
| **L4** | `claude code extra usage billing` *(alternativ: `max plan out of extra usage`)* |
| **Gold** | Post 79 — "PSA: The string 'HERMES.md' in your git commit history silently routes Claude Code billing to extra usage — cost me $200" (r/ClaudeAI, score=1481, sehr spezifischer Bug, Minimal-Repro, GH-Issue) — [permalink](https://reddit.com/r/ClaudeAI/comments/1svdm1w/) |
| **Validation** | Pending |

## Tupel 7 — Limit-Workarounds ohne Plan-Upgrade

| | |
|---|---|
| **L1** | Ich hit die Pro-Limits jede Woche am Mittwoch und will nicht auf Max upgraden. |
| **L2** | Wie kann ich CC's Workload auf andere/günstigere Modelle auslagern um meine Pro-Limits zu strecken? |
| **L3** | claude |
| **L4** | `claude code cheap model delegate` *(alternativ: `bypass claude code pro limit`)* |
| **Gold** | Post 63 — "I gave Claude Code a $0.02/call coworker and stopped hitting Pro limits — here's the full setup" (r/ClaudeAI, score=1775, CLI-Scripts die zu Kimi-K2.5 delegieren, CLAUDE.md-Routing-Rules, GH-Repo, konkrete Ergebnisse) — [permalink](https://reddit.com/r/ClaudeAI/comments/1t1o43w/) |
| **Validation** | Pending |

## Tupel 8 — Off-Label-Use: Binary Reverse Engineering

| | |
|---|---|
| **L1** | Ich überlege ob CC für non-typische-Coding-Aufgaben wie Binary-Reverse-Engineering oder Game-Modding taugt. |
| **L2** | Hat schon mal jemand CC erfolgreich für schwierige Reverse-Engineering-Aufgaben ohne Source/Docs genutzt? |
| **L3** | claude |
| **L4** | `claude code reverse engineering` *(alternativ: `claude code binary patching`)* |
| **Gold** | Post 9 — "I used Claude Code to reverse engineer a 13-year-old game binary and crack a restriction nobody had solved" (r/ClaudeAI, score=4115, Disney Infinity Binary-Patches, exaktes Methodik-Beschreibung Opus high-reasoning, 17 Patches, GH-Repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1ru3irp/) |
| **Validation** | Pending |

## Tupel 9 — Off-Label-Use: Unbekannte DSL aus Beispielen rekonstruieren

| | |
|---|---|
| **L1** | Ich habe Codebases in proprietären Sprachen ohne Online-Dokumentation und überlege ob CC die rekonstruieren kann. |
| **L2** | Kann CC eine unbekannte/proprietäre Programmiersprache aus Code-Beispielen + Spec-Dokument verstehen und einen Interpreter dafür bauen? |
| **L3** | claude |
| **L4** | `claude code legacy code reverse` *(alternativ: `claude reconstruct unknown language`)* |
| **Gold** | Post 11 — "I gave Claude my dead game's 30-year-old files and asked it to bring the game back to life" (r/ClaudeAI, score=3988, 1992 Game Resurrection, proprietäre Scripting-Language ohne Training-Data, vollständige Rekonstruktion 2273 Rooms, GH-Repo) — [permalink](https://reddit.com/r/ClaudeAI/comments/1sfsz67/) |
| **Validation** | Pending |

## Tupel 10 — Meta-Workflow: Wann Mensch übernehmen

| | |
|---|---|
| **L1** | CC baut alles was ich frage aber Design-Entscheidungen (sieht das gut aus?) trifft es nicht und ich verbringe Stunden mit visuellen Details. |
| **L2** | Wie sind andere damit umgegangen dass AI alles bauen kann aber Taste/Judgment-Calls 100% beim Menschen bleiben? |
| **L3** | claude |
| **L4** | `claude code design judgment` *(alternativ: `claude code hardest part`)* |
| **Gold** | Post 107 — "4 months of Claude Code and honestly the hardest part isn't coding" (r/ClaudeAI, score=971, ehrlicher Erfahrungsbericht 220k LOC iOS App, Design-Frustration + Real-User-Debugging) — [permalink](https://reddit.com/r/ClaudeAI/comments/1rr1069/) |
| **Validation** | Pending |

---

## Nächster Schritt — Validation Probe

Für jedes Tupel: L4-Query in den 4 discovered Subs laufen lassen (`restrict_sr=true`, gleiche Probe-7-Params), prüfen ob der Gold-Post zurückkommt und auf welchem Rang. Ergebnis pro Tupel:

- **HIT (Rank 1-10):** Pipeline funktioniert für diese Information-Need ohne weiteren Filter.
- **HIT (Rank 11-100):** Pipeline findet den Post aber Reduction-Heuristik muss ihn nach oben holen.
- **MISS:** Reddit's Intra-Sub-Search hat den Post nicht zurückgegeben. Mögliche Ursachen: L4-Query schlecht formuliert (alternatives Wording testen), Reddit-Index-Gap (Post existiert, wird aber nicht indiziert), oder API-/UI-Tokenisierungs-Diskrepanz (siehe Probe 6 OldThemes).

Das Validation-Probe-Script (kommt als nächste dev/-Iteration) reportiert pro Tupel den Rang oder MISS, plus die Top-10-Posts die statt des Gold-Posts gefunden wurden (für L4-Refinement).

## Erweiterungs-Ideen für die Suite

Aktuell 10 Tupel aus claude.md. Diversität-Lücken:
- Keine Multi-Sub-Tupel (alle 10 erwarten Gold in einem der 4 claude-Subs)
- Keine Tupel aus anderen Pools (fastapi/rust/context_window/etc.)
- Keine "negative Tupel" (L4-Queries für die es legitim keinen Gold-Post in den Subs gibt — Test ob Pipeline ehrlich "no results" liefert statt Garbage)

Nach erster Validation-Runde: ggf. Suite auf 15-20 Tupel ausbauen, davon 2-3 Negative-Tests.
