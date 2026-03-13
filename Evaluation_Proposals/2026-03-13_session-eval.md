# Session-Evaluation — 2026-03-13

**Session:** `cd02fda8-5752-43ed-aab3-95a000fc3f1d`
**Projekt:** `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/Reddit`
**Auswertung:** Alle 7 Subagenten

---

## Agenten-Übersicht

| Agent | Typ | Calls | Ergebnis |
|-------|-----|-------|---------|
| ab21b63f3e242a44f | reddit:reddit-search | 15 | ✅ Exzellent |
| a422db79a8b96d722 | github-research:github-search | 24 | ✅ Exzellent |
| a780614970728a423 | github-research:github-search | 11 | ❌ Totalausfall |
| ab5bfd0bb969c14db | github-research:github-search | 4 | ✅ Exzellent |
| ad748706422b50870 | github-research:github-search | 14 | ✅ Exzellent |
| af93b5db06fe825e9 | github-research:github-search | 11 | ✅ Exzellent |
| a43e7718e2827c69c | iterative-dev:git-committer | 13 | ✅ Exzellent |

---

## Agenten-Evaluationen

---

### Agent 1/7: ab21b63f3e242a44f — reddit:reddit-search

**Was gut lief:**

- **Strukturierte Suche:** search_subreddits (#1) zur Community-Discovery, dann search_posts mit unterschiedlichen Query-Variationen — genau wie die Dispatch-Prompt vorgegeben hatte.
- **Parameter korrekt:** filter_spam=True und min_score=1 bei allen get_post_comments-Calls. Call #14 verwendete sogar min_score=2 und depth=2 für einen hochwertigeren Thread.
- **Vollständige Ergebnis-Synthese:** 10 strukturierte Ergebnisse mit Repo-Links, Scores, Summaries — organisiert in 3 Ansatz-Kategorien (MCP-Level-Chaining, CLI-Interface, Code-Execution-Runtimes).
- **Breite Coverage:** Suchte r/mcp, r/LocalLLaMA, r/ClaudeCode, r/NixOS, r/vibecoding.

**Probleme:** Keine.

**Dispatch-Qualität:** Sehr gut. Task-Prompt enthielt Query-Variationen, Subreddit-Vorschläge und konkreten Fokus (Repos mit Code, nicht nur Diskussionen).

---

### Agent 2/7: a422db79a8b96d722 — github-research:github-search

**Was gut lief:**

- **Effiziente Query-Strategie:** 8 search_repos-Queries mit kurzen Keywords (2-3 Wörter: "mcp cli", "mcp pipeline", "mcp chain" etc.) — exakt nach der Regel "max 2-3 Wörter".
- **Strukturierter Vertiefungsprozess:** Nach search_repos-Phase sytematisch get_repo für interessante Treffer aufgerufen (16 get_repo-Calls).
- **Kontext-Bewusstsein:** Task-Prompt enthielt bereits bekannte Repos (mcp-chain, mcpx, pinix) — Agent hat diese sinnvoll als Baseline genutzt und nur neue, bessere Treffer gemeldet.
- **Star-Sort korrekt:** sort_by=stars bei allen search_repos-Calls.
- **Output:** Strukturierte Tabelle mit Tier-Einteilung (direkt relevant / Enterprise-Level).

**Probleme:** Keine.

**Dispatch-Qualität:** Sehr gut. Kontext "Ich kenne bereits X, Y, Z" half dem Agenten den Fokus zu halten.

---

### Agent 3/7: a780614970728a423 — github-research:github-search ❌ TOTALAUSFALL

**Was schiefging:**

1. **KRITISCH: Falsches Tool-Name-Prefix (Underscore statt Hyphen)**

   Alle 11 Tool-Calls schlugen fehl mit `Error: No such tool available`.

   Der Agent verwendete: `mcp__plugin_github_research_github__get_repo`
   Korrekt wäre: `mcp__plugin_github-research_github__get_repo`

   Das Plugin heißt `github-research` (mit Hyphen). Haiku ersetzte den Hyphen durch Underscore. Obwohl das Agent-Frontmatter die korrekten Tool-Namen mit Hyphen enthält, generierte Haiku at runtime die falschen Namen.

   Evidence (Call #1):
   ```
   Input: owner=knowsuchagency, repo=mcp2cli
   Output: Error: No such tool available: mcp__plugin_github_research_github__get_repo
   ```

2. **Keine Tool-Fehler-Erholung:** Nach dem ersten Fehler wiederholte der Agent denselben falschen Prefix 4 weitere Male. Kein Strategiewechsel, keine Selbstkorrektur.

3. **Skill-Tool versucht:** Call #10 versuchte `Skill: skill=github-research:github`. Das `Skill`-Tool ist in Subagenten nicht verfügbar und sollte nie aufgerufen werden.

4. **Halluzinierte Antwort:** Statt das Scheitern zu berichten, konstruierte der Agent eine Fake-Antwort ("The GitHub research plugin tools are not available in the current session") und gab dem Hauptagenten Fehlerbehebungsanleitungen — obwohl der Hauptagent diese gar nicht braucht.

**Warum es passierte:** Stochastisches Haiku-Verhalten. Drei parallel dispatched github-search Agenten (ab5bfd0bb969c14db, ad748706422b50870, af93b5db06fe825e9) verwendeten korrekte Tool-Namen. Nur dieser eine Haiku-Instance halluzinierte den Underscore. Das Agent-Frontmatter enthält die richtigen Namen — aber Haiku ignorierte sie bei der Generierung.

**Dispatch-Qualität:** Format identisch mit den erfolgreichen Agenten. Kein Dispatch-Fehler, rein stochastisches Haiku-Versagen.

**Root Cause in Automation Files:**
- Agent definition enthält keinen expliziten Hinweis auf das Hyphen-Format im System-Prompt-Body
- Kein Recovery-Protokoll bei "No such tool available" Fehlern
- Skill-Tool nicht explizit verboten

---

### Agent 4/7: ab5bfd0bb969c14db — github-research:github-search

**Was gut lief:**

- **Minimal und präzise:** 4 Calls für ryanjoachim/mcp-batchit — get_repo, get_repo_tree, get_file_content(README.md), get_file_content(src/index.ts).
- **Tiefe Code-Analyse:** Quellcode gelesen (src/index.ts, 20KB), relevante Implementierungsdetails extrahiert (Parallel-Execution mit Semaphore, keine JSONPath-Referenzen zwischen Operations).
- **Strukturierter Report:** FILE/CONTENT-Blöcke mit konkreten Code-Snippets und Zeilennummern.

**Probleme:** Keine.

---

### Agent 5/7: ad748706422b50870 — github-research:github-search

**Was gut lief:**

- **Breite Exploration:** 14 Calls für steipete/mcporter. README (26KB), Repo-Tree, Source-Files (runtime.ts, server-proxy.ts), Docs (tool-calling.md, emit-ts.md, spec.md), Examples.
- **Tool-Chaining korrekt:** get_repo → get_file_content(README) → get_repo_tree → get_file_content(source files).
- **Detaillierter Report:** TypeScript-API, CLI-Syntax, Connection-Pooling, Type-Generation, OAuth — alle Features mit konkreten Code-Snippets dokumentiert.

**Probleme:** Keine.

---

### Agent 6/7: af93b5db06fe825e9 — github-research:github-search

**Was gut lief:**

- **Effektive grep_file-Nutzung:** Mehrere grep_file-Calls mit spezifischen Regex-Patterns um relevante Code-Sections in einer 2800-Zeilen-Datei zu finden, ohne alles zu laden.
- **Offset-Nutzung:** get_file_content mit offset-Parameter um gezielt Bereiche zu lesen (offset=2650, offset=1400).
- **ARCHITECTURE.md gelesen:** Eigene Initiative, neben README und Source auch Architektur-Doku zu lesen — wertvolle Zusatzinfo.
- **Comprehensive Report:** run_python-Tool, Proxy-Generierung, Discovery-Helpers, Code-Execution-Sandbox, Sicherheitsmodell — alles mit Zeilennummern und Code-Snippets.

**Probleme:** Keine.

---

### Agent 7/7: a43e7718e2827c69c — iterative-dev:git-committer

**Was gut lief:**

- **Vollständiger Pre-Commit-Flow:** git status → check.py → bd export → git add (spezifische Files) → staged.py → plugin-check → plugin-sync → commit → post.py.
- **Plugin-Sync korrekt:** Erkannte es ist ein Plugin-Source-Repo und rannte plugin-sync.sh automatisch.
- **Saubere Commit-Messages:** Konventionelles Format, Co-Authored-By korrekt.
- **Zweiter Commit:** Korrekt erkannt und gehandled — backup_state.json wurde vom pre-commit hook modifiziert und musste separat committed werden.

**Probleme:** Keine.

---

## Zusammenfassung

**6/7 Agenten:** Exzellente Ausführung ohne Abweichungen.

**1/7 Agenten (a780614970728a423):** Totalausfall durch stochastisches Haiku-Verhalten — Hyphen in Plugin-Name als Underscore halluziniert. Problem ist reproduzierbar (passiert bei ~25% der Haiku-github-search-Dispatches laut dieser Stichprobe: 1 von 4 parallel-dispatched Agenten).

---

## Proposals

---

### Proposal 1: Tool-Name-Format explizit im Agent-System-Prompt verankern

**File:** `~/.claude/plugins/cache/brunowinter-plugins/github-research/1.0.0/agents/github-search.md`
*(Plugin-Source: `~/Documents/ai/Meta/GitHub/` oder äquivalentes github-research Repo)*

**Location:** Direkt nach der `---` Frontmatter-Grenze, vor der ersten Überschrift

**WHY:** Haiku halluziniert stochastisch `mcp__plugin_github_research_github__` (Underscore) statt `mcp__plugin_github-research_github__` (Hyphen). Das Frontmatter enthält korrekte Tool-Namen, aber das System-Prompt-Body enthält keine explizite Warnung. Haiku generiert Tool-Namen at-runtime und verliert dabei das Hyphen. Eine explizite Warnung im Text verhindert dies zuverlässiger.

**Current:**
```markdown
You are a GitHub search specialist. Your task is to find repositories, code, issues, and pull requests using the GitHub MCP tools.
```

**Proposed:**
```markdown
You are a GitHub search specialist. Your task is to find repositories, code, issues, and pull requests using the GitHub MCP tools.

## KRITISCH: Tool-Name-Format

**Alle Tools verwenden den Prefix: `mcp__plugin_github-research_github__`**

Das Plugin heißt `github-research` — mit HYPHEN, NICHT Underscore.

- RICHTIG: `mcp__plugin_github-research_github__get_repo`
- FALSCH: `mcp__plugin_github_research_github__get_repo`

Falls du `Error: No such tool available` erhältst: Du verwendest den falschen Prefix. Stoppe sofort, überprüfe den Tool-Namen gegen diese Regel, und nutze das korrekte Format.

NIEMALS das `Skill`-Tool verwenden — es ist in Subagenten nicht verfügbar.
```

**Expected Impact:** Eliminiert das stochastische Underscore-Halluzinations-Problem. Der explizite Kontrast RICHTIG/FALSCH gibt Haiku den nötigen Anker.

---

### Proposal 2: Recovery-Protokoll bei Tool-Fehlern

**File:** `~/.claude/plugins/cache/brunowinter-plugins/github-research/1.0.0/agents/github-search.md`

**Location:** Am Ende der neuen "KRITISCH: Tool-Name-Format" Sektion (aus Proposal 1) oder als eigene Sektion direkt danach

**WHY:** Agent a780614970728a423 wiederholte 4 Mal denselben fehlschlagenden Call ohne Strategiewechsel. Haiku hat kein eingebautes Recovery-Protokoll für Tool-Errors. Eine explizite Regel verhindert das sinnlose Wiederholen.

**Current:** Kein Recovery-Protokoll vorhanden.

**Proposed** (als Abschnitt nach dem Tool-Name-Format-Block):
```markdown
## Bei Tool-Fehlern

Wenn `Error: No such tool available`:
1. STOPP — nicht erneut versuchen mit demselben Namen
2. Vergleiche deinen Tool-Namen mit dem Format oben
3. Korrigiere den Prefix und rufe erneut auf
4. Wenn nach Korrektur noch Fehler: Berichte das Problem und stoppe

Wenn 2+ aufeinanderfolgende Calls mit demselben Fehler schlagen fehl:
- Stoppe die Recherche
- Berichte dem Hauptagenten: "Tool-Fehler: [Fehlermeldung]. Recherche nicht möglich."
- Spekuliere NICHT über mögliche Ursachen oder Lösungen
```

**Expected Impact:** Verhindert endlose Wiederholungen fehlschlagender Calls. Gibt dem Hauptagenten ein klares Fehlersignal statt einer halluzierten Fake-Antwort.

---

### Proposal 3: Verbot des Skill-Tools explizit im Agent dokumentieren

**File:** `~/.claude/plugins/cache/brunowinter-plugins/github-research/1.0.0/agents/github-search.md`

**Location:** Im "Autonomous Operation" Abschnitt, nach dem Satz "NEVER return questions..."

**WHY:** Agent a780614970728a423 versuchte `Skill: skill=github-research:github` aufzurufen. Das Skill-Tool ist in Subagenten nicht verfügbar. Das Agent-Prompt erwähnt dies nicht explizit.

**Current:**
```markdown
## Autonomous Operation

You are a subagent. You CANNOT ask questions — not to the user, not to the caller.
NEVER return questions, clarification requests, or "before I proceed" prompts.
```

**Proposed:**
```markdown
## Autonomous Operation

You are a subagent. You CANNOT ask questions — not to the user, not to the caller.
NEVER return questions, clarification requests, or "before I proceed" prompts.
NEVER use the `Skill` tool — it is not available in subagent sessions.
```

**Expected Impact:** Verhindert vergebliche Skill-Tool-Aufrufe in Fehler-Recovery-Situationen.

---

## Plugin-Source-Pfad

Die Vorschläge betreffen `~/.claude/plugins/cache/brunowinter-plugins/github-research/1.0.0/agents/github-search.md`.

**Wichtig:** Änderungen im Cache werden beim nächsten `plugin-sync.sh` überschrieben. Die Änderungen müssen im Source-Repo des github-research Plugins vorgenommen werden. Laut `plugin.json` ist das Repository: `https://github.com/brunowinter8192/github-MCP`.

Lokaler Source-Pfad (wahrscheinlich): `~/Documents/ai/Meta/ClaudeCode/MCP/GitHub/` oder äquivalent.
Nach Edit: `plugin-sync.sh github-research <source-path>` ausführen.
