# Meta-Tool Probe — Index + Search Run (2026-05-26 22:13)

## Run Configuration

- Query: `context window claude code`
- Sort modes (5): relevance, hot, top, new, comments
- Limit per call: 5
- RAG Collection: `reddit_meta_probe` (ephemeral; re-purged each run via `rag-cli delete --collection reddit_meta_probe`)
- Pipeline: `workflow.py index-dir --force` (chunk=2000/overlap=400 prod defaults; dense embeddings only; sparse_embedding column stays NULL; matches prod search_hybrid which is dense+rerank-only, no splade read) + `rag-cli search_hybrid` (top_k=12, dense, no reranker)

## Fetch Stats

- Calls: 5
- Posts post-dedup (unique): 20
- Posts with non-empty selftext: 19
- Selftext length distribution:
  - 0 (image/link-only): 1 posts
  - 1–200: 0 posts
  - 201–500: 1 posts
  - 501–1000: 0 posts
  - 1001–2000: 3 posts
  - 2001–5000: 8 posts
  - 5000+: 7 posts
- Total raw selftext bytes: 156,155
- Total markdown bytes (incl. headers): 165,548

## Indexing Stats

- Indexing duration: 128.3s
- Files indexed: 20
- Chunks created: 119
- Avg chunks per post: 6.0

## RAG Search Results (top 12)

### Result 1 — score=0.999629
**Source Post:** r/ClaudeAI | 1tm594m | "Claude code - Cultivate your context window to get the max out of your tokens" | Score=5 Comments=4
**Permalink:** https://reddit.com/r/ClaudeAI/comments/1tm594m/claude_code_cultivate_your_context_window_to_get/
**Chunk Index:** 0
**Content:**
> # Claude code - Cultivate your context window to get the max out of your tokens
> 
> **Subreddit:** r/ClaudeAI
> **Post ID:** 1tm594m
> **Author:** u/LifeEducational
> **Score:** 5 | **Comments:** 4
> **Created:** 2026-05-24
> **Permalink:** https://reddit.com/r/ClaudeAI/comments/1tm594m/claude_code_cultivate_your_context_window_to_get/
> **URL:** https://www.reddit.com/r/ClaudeAI/comments/1tm594m/claude_code_cultivate_your_context_window_to_get/
> 
> ---
> 
> Many times during the start of the session or when you have cleared or compacted the session, claude tends to read the entire codebase resulting in context window bloating. if your repo is large and/or if you are working with multiple repos it means your context window will have a lot of stuff which are not really relevant for the feature work that you are doing rn. 
> 
> Instead of claude having to read the entire codebase you have a map of your repos at different granularity and guide claude using [claude.md](http://claude.md) file to read the map. this helps claude get the context better without the context window bloating.
> 
> if you are working on typescript/javascript based repos you can check what i built here in this repo: [https://github.com/justinjamesmathew/tokenmax-mcp](https://github.com/justinjamesmathew/tokenmax-mcp)
> 
> the idea is to have three tiers of structural context loaded at three different times.
> 
> The Registry is a small directory of every repo that is registered, with a short paragraph for each covering what it does, what stack it uses, where it lives, and when it was last indexed. It loads automatically into every Claude Code session via \~/.claude/[CLAUDE.md](http://claude.md/), so Claude knows what exists from the moment a session starts.

### Result 2 — score=0.99794
**Source Post:** r/freesoftware | 1tnlgga | "PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=4 Comments=0
**Permalink:** https://reddit.com/r/freesoftware/comments/1tnlgga/prismodev_local_cli_for_finding_and_reducing_ai/
**Chunk Index:** 0
**Content:**
> # PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor
> 
> **Subreddit:** r/freesoftware
> **Post ID:** 1tnlgga
> **Author:** u/Sad_Source_6225
> **Score:** 4 | **Comments:** 0
> **Created:** 2026-05-25
> **Permalink:** https://reddit.com/r/freesoftware/comments/1tnlgga/prismodev_local_cli_for_finding_and_reducing_ai/
> **URL:** https://www.reddit.com/r/freesoftware/comments/1tnlgga/prismodev_local_cli_for_finding_and_reducing_ai/
> 
> ---
> 
> GitHub: [https://github.com/shanirsh/prismodev](https://github.com/shanirsh/prismodev)
> 
> AI coding agents like Claude Code, Codex, and Cursor can burn a lot of tokens on things that do not help you ship. I started digging through local Claude Code and Codex logs after spending more than expected and found a lot of context waste: generated artifacts, oversized instruction files, repeated tool output, broad repo exploration, stale session state, lockfiles, logs, and command loops.
> 
> So I built PrismoDev, an open-source local CLI that reads repo files plus local Claude Code / Codex logs and shows where token/context waste is coming from. No API keys, no login, nothing leaves your machine.
> 
> The project has a few layers:
> 
> \`doctor\` cleans up the repo before a session. It flags missing \`.claudeignore\` / \`.cursorignore\`, oversized \`CLAUDE.md\` / \`AGENTS.md\`, exposed build/log artifacts, and generates compact \`.prismo/\` context packs. On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.

### Result 3 — score=0.997903
**Source Post:** r/AskVibecoders | 1tnnfs2 | "local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=3 Comments=2
**Permalink:** https://reddit.com/r/AskVibecoders/comments/1tnnfs2/local_cli_for_finding_and_reducing_ai_coding/
**Chunk Index:** 0
**Content:**
> # local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor
> 
> **Subreddit:** r/AskVibecoders
> **Post ID:** 1tnnfs2
> **Author:** u/Sad_Source_6225
> **Score:** 3 | **Comments:** 2
> **Created:** 2026-05-25
> **Permalink:** https://reddit.com/r/AskVibecoders/comments/1tnnfs2/local_cli_for_finding_and_reducing_ai_coding/
> **URL:** https://www.reddit.com/r/AskVibecoders/comments/1tnnfs2/local_cli_for_finding_and_reducing_ai_coding/
> 
> ---
> 
> GitHub: [https://github.com/shanirsh/prismodev](https://github.com/shanirsh/prismodev)
> 
> AI coding agents like Claude Code, Codex, and Cursor can burn a lot of tokens on things that do not help you ship. I started digging through local Claude Code and Codex logs after spending more than expected and found a lot of context waste: generated artifacts, oversized instruction files, repeated tool output, broad repo exploration, stale session state, lockfiles, logs, and command loops.
> 
> So I built  an open-source local CLI that reads repo files plus local Claude Code / Codex logs and shows where token/context waste is coming from. No API keys, no login, nothing leaves your machine.
> 
> The project has a few layers:
> 
> \`doctor\` cleans up the repo before a session. It flags missing \`.claudeignore\` / \`.cursorignore\`, oversized \`CLAUDE.md\` / \`AGENTS.md\`, exposed build/log artifacts, and generates compact \`.prismo/\` context packs. On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.

### Result 4 — score=0.996952
**Source Post:** r/coolgithubprojects | 1tnl5fs | "PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=6 Comments=5
**Permalink:** https://reddit.com/r/coolgithubprojects/comments/1tnl5fs/prismodev_local_cli_for_finding_and_reducing_ai/
**Chunk Index:** 0
**Content:**
> # PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor
> 
> **Subreddit:** r/coolgithubprojects
> **Post ID:** 1tnl5fs
> **Author:** u/Sad_Source_6225
> **Score:** 6 | **Comments:** 5
> **Created:** 2026-05-25
> **Permalink:** https://reddit.com/r/coolgithubprojects/comments/1tnl5fs/prismodev_local_cli_for_finding_and_reducing_ai/
> **URL:** https://i.redd.it/o2z6319zgc3h1.png
> 
> ---
> 
> GitHub: [https://github.com/shanirsh/prismodev](https://github.com/shanirsh/prismodev)
> 
> AI coding agents like Claude Code, Codex, and Cursor can burn a lot of tokens on things that do not help you ship. I started digging through local Claude Code and Codex logs after spending more than expected and found a lot of context waste: generated artifacts, oversized instruction files, repeated tool output, broad repo exploration, stale session state, lockfiles, logs, and command loops.
> 
> So I built PrismoDev, an open-source local CLI that reads repo files plus local Claude Code / Codex logs and shows where token/context waste is coming from. No API keys, no login, nothing leaves your machine.
> 
> The project has a few layers:
> 
> \`doctor\` cleans up the repo before a session. It flags missing \`.claudeignore\` / \`.cursorignore\`, oversized \`CLAUDE.md\` / \`AGENTS.md\`, exposed build/log artifacts, and generates compact \`.prismo/\` context packs. On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.

### Result 5 — score=0.99085
**Source Post:** r/ClaudeAI | 1tnj3a1 | "Reliable way to switch between 2 Claude Pro accounts on Claude Code (Windows) ?" | Score=3 Comments=3
**Permalink:** https://reddit.com/r/ClaudeAI/comments/1tnj3a1/reliable_way_to_switch_between_2_claude_pro/
**Chunk Index:** 0
**Content:**
> # Reliable way to switch between 2 Claude Pro accounts on Claude Code (Windows) ?
> 
> **Subreddit:** r/ClaudeAI
> **Post ID:** 1tnj3a1
> **Author:** u/AlphaZed147
> **Score:** 3 | **Comments:** 3
> **Created:** 2026-05-25
> **Permalink:** https://reddit.com/r/ClaudeAI/comments/1tnj3a1/reliable_way_to_switch_between_2_claude_pro/
> **URL:** https://www.reddit.com/r/ClaudeAI/comments/1tnj3a1/reliable_way_to_switch_between_2_claude_pro/
> 
> ---
> 
> J'ai deux comptes Claude Pro sur Claude Code (un professionnel et un personnel) sous Windows et j'essaie de passer de l'un à l'autre sans avoir à refaire toute la procédure de connexion (identifiant, code, copier-coller du code, etc.) à chaque fois.
> 
> J'ai principalement identifié :
> 
> * `%USERPROFILE%\.claude\`
> * `%USERPROFILE%\.claude.json`
> 
> y compris `.credentials.json` à l'intérieur de `.claude`.
> 
> J'ai essayé de sauvegarder et de restaurer ces éléments pour changer de compte, et cela fonctionne temporairement (nom de compte correct, quota correct, etc.). Mais après quelques heures, ou généralement une journée, lorsque je reviens au compte que je n'utilisais pas, le code Claude affiche :
> 
> `Please run /login · API Error: 401 Invalid authentication credentials`
> 
> Problème de jeton d'actualisation, peut-être ?
> 
> Par contre, si je reste sur le même compte (sans changer), même sans utiliser l'ordinateur, je peux rester connecté très longtemps sans problème.
> 
> Avez-vous une meilleure solution ?
> 
> PS : J'ai aussi testé `cswap` et j'obtiens la même erreur.  
> Sur une autre machine le compte qui m'affiche 401 fonctionne encore, connecté depuis des jours et avec la même IP publique

### Result 6 — score=0.973395
**Source Post:** r/ClaudeAI | 1tm594m | "Claude code - Cultivate your context window to get the max out of your tokens" | Score=5 Comments=4
**Permalink:** https://reddit.com/r/ClaudeAI/comments/1tm594m/claude_code_cultivate_your_context_window_to_get/
**Chunk Index:** 1
**Content:**
> context loaded at three different times.
> 
> The Registry is a small directory of every repo that is registered, with a short paragraph for each covering what it does, what stack it uses, where it lives, and when it was last indexed. It loads automatically into every Claude Code session via \~/.claude/[CLAUDE.md](http://claude.md/), so Claude knows what exists from the moment a session starts.
> 
> Per-repo codemaps are the second layer.  Codemaps cover architecture, conventions, public APIs, and file purposes for one specific repo. These only load when the current task actually touches that repo. this compresses the input tokens 33x as measured by 1 of my active projects.
> 
> Just-in-time tools are the third layer. When Claude needs precise information like exact lines or the current source, the tools fetch it on demand from the live file. There's a CLI version (codemap find, codemap read) and an MCP version with the same capabilities exposed in-session.
> 
> Super curious to learn your thoughts. please let me know what you guys think about this.

### Result 7 — score=0.804238
**Source Post:** r/techbeat | 1toiiry | "Uber COO Questions AI Spending Value Amid Budget Overruns" | Score=1 Comments=0
**Permalink:** https://reddit.com/r/techbeat/comments/1toiiry/uber_coo_questions_ai_spending_value_amid_budget/
**Chunk Index:** 0
**Content:**
> # Uber COO Questions AI Spending Value Amid Budget Overruns
> 
> **Subreddit:** r/techbeat
> **Post ID:** 1toiiry
> **Author:** u/Cute-Guarantee-1676
> **Score:** 1 | **Comments:** 0
> **Created:** 2026-05-26
> **Permalink:** https://reddit.com/r/techbeat/comments/1toiiry/uber_coo_questions_ai_spending_value_amid_budget/
> **URL:** https://fortune.com/2026/05/26/uber-coo-ai-spending-tokens-claude-code/
> 
> ---
> 
> Uber's COO Andrew Macdonald questions the direct link between the company's surging AI spending, particularly on Claude Code, and tangible consumer-facing features after rapidly exceeding its 2026 budget. This reflects a broader enterprise AI challenge where increasing agentic model usage, despite falling per-unit token costs, drives higher overall expenses and prompts companies to re-evaluate ROI.

### Result 8 — score=0.298498
**Source Post:** r/AskVibecoders | 1tnnfs2 | "local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=3 Comments=2
**Permalink:** https://reddit.com/r/AskVibecoders/comments/1tnnfs2/local_cli_for_finding_and_reducing_ai_coding/
**Chunk Index:** 1
**Content:**
> On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.
> 
> \`shield\` keeps noisy commands from flooding the agent context. \`npx getprismo shield -- npm test\` stores full stdout/stderr locally and returns only a compact summary. You can search the stored output later with \`npx getprismo shield search "AUTH\_FAILURE"\`.
> 
> \`firewall\` gives agents a task-scoped context boundary. \`npx getprismo firewall auth-bug\` creates allow/block context files before a task starts, and \`npx getprismo cc timeline --firewall --task auth-bug\` can turn a postmortem into suggested allow/block rules for the next session.
> 
> \`mcp\` starts a local MCP server so compatible agents can call PrismoDev directly instead of pasting huge logs into chat.
> 
> Everything runs locally and reads logs from \`\~/.codex/sessions/\` and \`\~/.claude/projects/\`.
> 
> [](https://www.reddit.com/submit/?source_id=t3_1tnlgga&composer_entry=crosspost_prompt)

### Result 9 — score=0.252109
**Source Post:** r/coolgithubprojects | 1tnl5fs | "PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=6 Comments=5
**Permalink:** https://reddit.com/r/coolgithubprojects/comments/1tnl5fs/prismodev_local_cli_for_finding_and_reducing_ai/
**Chunk Index:** 1
**Content:**
> On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.
> 
> \`shield\` keeps noisy commands from flooding the agent context. \`npx getprismo shield -- npm test\` stores full stdout/stderr locally and returns only a compact summary. You can search the stored output later with \`npx getprismo shield search "AUTH\_FAILURE"\`.
> 
> \`firewall\` gives agents a task-scoped context boundary. \`npx getprismo firewall auth-bug\` creates allow/block context files before a task starts, and \`npx getprismo cc timeline --firewall --task auth-bug\` can turn a postmortem into suggested allow/block rules for the next session.
> 
> \`mcp\` starts a local MCP server so compatible agents can call PrismoDev directly instead of pasting huge logs into chat.
> 
> Everything runs locally and reads logs from \`\~/.codex/sessions/\` and \`\~/.claude/projects/\`.

### Result 10 — score=0.252109
**Source Post:** r/freesoftware | 1tnlgga | "PrismoDev: local CLI for finding and reducing AI coding context waste - codex, claude code, and cursor" | Score=4 Comments=0
**Permalink:** https://reddit.com/r/freesoftware/comments/1tnlgga/prismodev_local_cli_for_finding_and_reducing_ai/
**Chunk Index:** 1
**Content:**
> On my repo it moved the score from 79 to 91 in one run.
> 
> \`watch\` monitors sessions while they are happening. \`npx getprismo watch --agents\` shows live context pressure, repeated file reads, generated artifact leaks, tool-output floods, possible loops, and multi-agent coordination issues, like two agents repeatedly loading the same file or leaking the same generated artifacts into context.
> 
> \`shield\` keeps noisy commands from flooding the agent context. \`npx getprismo shield -- npm test\` stores full stdout/stderr locally and returns only a compact summary. You can search the stored output later with \`npx getprismo shield search "AUTH\_FAILURE"\`.
> 
> \`firewall\` gives agents a task-scoped context boundary. \`npx getprismo firewall auth-bug\` creates allow/block context files before a task starts, and \`npx getprismo cc timeline --firewall --task auth-bug\` can turn a postmortem into suggested allow/block rules for the next session.
> 
> \`mcp\` starts a local MCP server so compatible agents can call PrismoDev directly instead of pasting huge logs into chat.
> 
> Everything runs locally and reads logs from \`\~/.codex/sessions/\` and \`\~/.claude/projects/\`.

### Result 11 — score=0.008141
**Source Post:** r/codex | 1toiid5 | "I built a local graph layer so Codex stops rediscovering my repo before every edit" | Score=0 Comments=0
**Permalink:** https://reddit.com/r/codex/comments/1toiid5/i_built_a_local_graph_layer_so_codex_stops/
**Chunk Index:** 1
**Content:**
> tell Codex:
> 
> ```text
> Before editing, read .reposcry/AI_CONTEXT.md and use it as the repo map for this task.
> ```
> 
> After edits:
> 
> ```bash
> reposcry-update --changed --base main
> reposcry validate main HEAD
> ```
> 
> 
> It is like a local repo-memory layer for Codex and other platforms, so the agent starts with useful structure instead of doing repo archaeology every time.
> 
> What I’m trying to test:
> 
> 1. Does this reduce pointless repo exploration?
> 2. Does Codex make fewer wrong-file edits when given a context pack first?
> 3. What kind of repo makes this approach fail?
> 4. What should the Codex install template include by default?
> 
> GitHub:
> 
> https://github.com/zibouddd/reposcry
> 
> I’m especially interested in feedback from people using Codex on medium/large repos, monorepos, or messy legacy projects.

### Result 12 — score=0.007108
**Source Post:** r/codex | 1toiid5 | "I built a local graph layer so Codex stops rediscovering my repo before every edit" | Score=0 Comments=0
**Permalink:** https://reddit.com/r/codex/comments/1toiid5/i_built_a_local_graph_layer_so_codex_stops/
**Chunk Index:** 0
**Content:**
> # I built a local graph layer so Codex stops rediscovering my repo before every edit
> 
> **Subreddit:** r/codex
> **Post ID:** 1toiid5
> **Author:** u/raaaaapl
> **Score:** 0 | **Comments:** 0
> **Created:** 2026-05-26
> **Permalink:** https://reddit.com/r/codex/comments/1toiid5/i_built_a_local_graph_layer_so_codex_stops/
> **URL:** https://i.redd.it/qbin9m8yfj3h1.png
> 
> ---
> 
> I’ve been using Codex on large projects, and one pattern kept annoying me:
> 
> Codex is good at editing, but it often spends a lot of the session rediscovering the same repo structure.
> 
> It will:
> 
> * inspect the same files again
> * open 15–40 files before editing
> * rediscover imports, callers, tests, and dependencies
> 
> So I built **RepoScry**.
> 
> The idea is simple:
> 
> > Before Codex edits, give it a small task-specific repo context pack instead of making it re-read the whole project.
> 
> RepoScry builds a local code graph, then outputs a Markdown file Codex can read first.
> 
> The context pack can include:
> 
> * relevant files
> * symbols
> * dependencies
> * reverse dependencies
> * likely affected flows
> * validation commands
> * tests that may matter
> 
> Basic Codex flow:
> 
> ```bash
> reposcry init
> reposcry install --platform codex
> reposcry index --no-semantic
> ```
> 
> Then generate a task-specific context pack:
> 
> ```bash
> reposcry context "fix auth session expiry bug" \
>   --strict \
>   --budget 20000 \
>   --format markdown > .reposcry/AI_CONTEXT.md
> ```
> 
> Then tell Codex:
> 
> ```text
> Before editing, read .reposcry/AI_CONTEXT.md and use it as the repo map for this task.
> ```
> 
> After edits:
> 
> ```bash
> reposcry-update --changed --base main
> reposcry validate main HEAD
> ```
> 
> 
> It is like a local repo-memory layer for Codex and other platforms, so the agent starts with useful structure instead of doing repo archaeology every time.
> 
> What I’m trying to test:

*12 results from 7 distinct post(s)*

## Distinct Post Coverage

| Post (subreddit / id) | Chunks in top-12 | Min rank |
|---|---|---|
| r/ClaudeAI / 1tm594m | 2 | 1 |
| r/freesoftware / 1tnlgga | 2 | 2 |
| r/AskVibecoders / 1tnnfs2 | 2 | 3 |
| r/coolgithubprojects / 1tnl5fs | 2 | 4 |
| r/ClaudeAI / 1tnj3a1 | 1 | 5 |
| r/techbeat / 1toiiry | 1 | 7 |
| r/codex / 1toiid5 | 2 | 11 |

## Observations

- Score range top-12: 0.007108 – 0.999629
- 7 distinct post(s) in top-12 (low diversity — few posts dominate chunks)
- Implicit ground-truth post `1tfjja8` NOT in top-12 — potential recall signal
- Avg score: 0.631573