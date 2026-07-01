# Layer-4 Validation — Tupel 5: "claude code cache bug"

Query: `claude code cache bug`
Expected Gold-Post: `1s7mitf` in r/ClaudeCode ([permalink](https://reddit.com/r/ClaudeCode/comments/1s7mitf/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeCode)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeAI** · score=2752 · comments=231 · upvote_ratio=0.97 · age=57d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1s8zxt4/thanks_to_the_leaked_source_code_for_claude_code/)

**Thanks to the leaked source code for Claude Code, I used Codex to find and patch the root cause of the insane token drain in Claude Code and patched it. Usage limits are back to normal for me!**

[https://github.com/Rangizingo/cc-cache-fix/tree/main](https://github.com/Rangizingo/cc-cache-fix/tree/main)

Edit : to be clear, I prefer Claude and Claude code. I would have much rather used it to find and fix this issue, but I couldn’t because I had no usage left 😂. So, I used codex. This is NOT a shill post for codex. It’s good but I think Claude code and Claude are better. 

Disclaimer : Codex found and fixed this, not me. I work in IT and know how to ask the right questions, but it did the work. Giving you this as is cause it's been steady for the last 2 hours for me. My 5 hour usage is at 6% which is normal! Let's be real you're probably just gonna tell claude to clone this repo, and apply it so here is the repo lol. I main Linux but I had codex write stuff that should work across OS. Works on my Mac too.

Also Codex wrote everything below this, not me. I spent a full session reverse-engineering the minified cli.js and found two bugs that silently nuke prompt caching on resumed sessions.

What's actually happening Claude Code has a function called db8 that filters what gets saved to your session files (the JSONL files in \~/.claude/projects/). For non-Anthropic users, it strips out ALL attachment-type messages. Sounds harmless, except some of those attachments are deferred\_tools\_delta records that track which tools have already been announced to the model.

When you resume a session, Claude Code scans your message history to figure out "what tools did I already tell the model about?" But because db8 nuked those records from the session file, it finds nothing. So it re-announces every single deferred tool from scratch. Every. Single. Resume.

This breaks the cache prefix in three ways:

The system reminders that were at messages\[0\] in the fresh session now land at messages\[N\] The billing hash (computed from your first user message) changes because the first message content is different The cache\_control breakpoint shifts because the message array is a different length Net result: your entire conversation gets rebuilt as cache\_creation tokens instead of hitting cache\_read. The longer the conversation, the worse it gets.

The numbers from my actual session Stock claude, same conversation, watching the cache ratio drop with every turn:

Turn 1:  cache\_read: 15,451  cache\_creation:  7,473  ratio: 67% Turn 5:  cache\_read: 15,451  cache\_creation: 16,881  ratio: 48% Turn 10: cache\_read: 15,451  cache\_creation: 35,006  ratio: 31% Turn 15: cache\_read: 15,451  cache\_creation: 42,970  ratio: 26% cache\_read NEVER moved. Stuck at 15,451 (just the system prompt). Everything else was full-price token processing.

After applying the patch:

Turn 1 (resume): cache\_read:  7,208  cache\_creation: 49,748  ratio: 13%  (structural reset, expected) Turn 2:          cache\_read: 56,956  cache\_creation:    728  ratio: 99% Turn 3:          cache\_read: 57,684  cache\_creation:    611  ratio: 99% 26% to 99%. That's the difference.

There's also a second bug The standalone binary (the one installed at \~/.local/share/claude/) uses a custom Bun fork that rewrites a sentinel value cch=00000 in every outgoing API request. If your conversation happens to contain that string, it breaks the cache prefix. Running via Node.js (node cli.js) instead of the binary eliminates this entirely.

Related issues: anthropics/claude-code#40524 and anthropics/claude-code#34629

The fix Two parts:

1. Run via npm/Node.js instead of the standalone binary. This kills the sentinel replacement bug.

The original db8:

function db8(A){ if(A.type==="attachment"&&ss1()!=="ant"){ if(A.attachment.type==="hook\_additional\_context" &&a6(process.env.CLAUDE\_CODE\_SAVE\_HOOK\_ADDITIONAL\_CONTEXT))return!0; return!1  // ← drops EVERYTHING else, including deferred\_tools\_delta } if(A.type==="progress"&&Ns6(A.data?.type))return!1; return!0 } The patched version just adds two types to the allowlist:

if(A.attachment.type==="deferred\_tools\_delta")return!0; if(A.attachment.type==="mcp\_instructions\_delta")return!0; That's it. Two lines. The deferred tool announcements survive to the session file, so on resume the delta computation sees "I already announced these" and doesn't re-emit them. Cache prefix stays stable.

How to apply it yourself I wrote a patch script that handles everything. Tested on v2.1.81 with Max x20.

mkdir -p \~/cc-cache-fix && cd \~/cc-cache-fix

# Install the npm version locally (doesn't touch your stock claude)

npm install @anthropic-ai/claude-code@2.1.81

# Back up the original

cp node\_modules/@anthropic-ai/claude-code/cli.js node\_modules/@anthropic-ai/claude-code/cli.js.orig

# Apply the patch (find db8 and add the two allowlist lines)

python3 -c " import sys path = 'node\_modules/@anthropic-ai/claude-code/cli.js' with open(path) as f: src = f.read()

old = 'if(A.attachment.type==="hook\_additional\_context"&&a6(process.env.CLAUDE\_CODE\_SAVE\_HOOK\_ADDITIONAL\_CONTEXT))return!0;return!1}' new = old.replace('return!1}', 'if(A.attachment.type==="deferred\_tools\_delta")return!0;' 'if(A.attachment.type==="mcp\_instructions\_delta")return!0;' 'return!1}')

if old not in src: print('ERROR: pattern not found, wrong version?'); sys.exit(1) src = src.replace(old, new, 1)

with open(path, 'w') as f: f.write(src) print('Patched. Verify:') print('  FOUND' if new.split('return!1}')\[0\] in open(path).read() else '  FAILED') "

# Run it

node node\_modules/@anthropic-ai/claude-code/cli.js Or make a wrapper script so you can just type claude-patched:

cat > \~/.local/bin/claude-patched << 'EOF'

# !/usr/bin/env bash

exec node \~/cc-cache-fix/node\_modules/@anthropic-ai/claude-code/cli.js "$@" EOF chmod +x \~/.local/bin/claude-patched Stock claude stays completely untouched. Zero risk.

What you should see Run a session, resume it, check the JSONL:

# Check your latest session's cache stats

tail -50 \~/.claude/projects/*/*.jsonl | python3 -c " import sys, json for line in sys.stdin: try: d = json.loads(line.strip()) except: continue u = d.get('usage') or d.get('message',{}).get('usage') if not u or 'cache\_read\_input\_tokens' not in u: continue cr, cc = u.get('cache\_read\_input\_tokens',0), u.get('cache\_creation\_input\_tokens',0) total = cr + cc + u.get('input\_tokens',0) print(f'CR:{cr:>7,}  CC:{cc:>7,}  ratio:{cr/total\*100:.0f}%' if total else '') " If consecutive resumes show cache\_read growing and cache\_creation staying small, you're good.

Note: The first resume after a fresh session will still show low cache\_read (the message structure changes going from fresh to resumed). That's normal. Every resume after that should hit 95%+ cache ratio.

Caveats Tested on v2.1.81 only. Function names are minified and will change across versions. The patch script pattern-matches on the exact db8 string, so it'll fail safely if the code changes. This doesn't help with output tokens, only input caching. If Anthropic fixes this upstream, you can just go back to stock claude and delete the patch directory. Hopefully Anthropic picks this up. The fix is literally two lines in their source.

---

### Rank 2
**r/ClaudeAI** · score=956 · comments=141 · upvote_ratio=0.98 · age=58d [gh: 2] · [permalink](https://reddit.com/r/ClaudeAI/comments/1s7mkn3/psa_claude_code_has_two_cache_bugs_that_can/)

**PSA: Claude Code has two cache bugs that can silently 10-20x your API costs — here's the root cause and workarounds**

Edit: Issues linked in the description have been closed as resolved. Unfortunately I can't verify those claims as I'm away from my PC.

I spent the past few days reverse-engineering the Claude Code standalone binary (228MB ELF, Ghidra + MITM proxy + radare2) and found two independent bugs that cause prompt cache to break, silently inflating costs by 10-20x. Posting this so others can protect themselves.

## Bug 1: Sentinel replacement in standalone binary breaks cache when conversation discusses billing internals

**Issue:** [anthropics/claude-code#40524](https://github.com/anthropics/claude-code/issues/40524)

The standalone Claude Code binary (the one you get from `claude.ai/install.sh` or `npm install -g`) contains a **native-layer string replacement** baked into Anthropic's custom Bun fork. It's injected into the Zig HTTP header builder function — the same function that builds `Content-Length`, `User-Agent`, etc.

On every API request to `/v1/messages`, if the `anthropic-version` header is present, it searches the JSON request body for `cch=00000` (the billing attribution sentinel) and replaces `00000` with a 5-char hex derived from hashing the body. This happens **after** `JSON.stringify` but **before** TLS encryption — completely invisible from JavaScript.

**When does this cause problems?** The replacement targets the **first** occurrence in the body. Since `messages[]` comes before `system[]` in the serialized JSON, if your conversation history contains the literal sentinel (e.g., from reading the CC bundle source, discussing billing headers, or having it in your CLAUDE.md), the sentinel in messages gets replaced instead of the one in `system[0]`. This changes your messages content every request → cache prefix broken → full cache rebuild (~$0.04-0.15 per request depending on context size).

In normal usage (not discussing CC internals), only `system[0]` is affected, and since it has `cache_control: null`, it doesn't impact caching.

**Workaround:** Run Claude Code via `npx @anthropic-ai/claude-code`* instead of the standalone binary. The replacement mechanism exists only in the custom Bun fork compiled into the standalone — the npm package running on standard Bun/Node has no replacement. Confirmed experimentally: same JS, same bytecode, zero replacement on npx.

*- Do not blindly use that command, verify what it does (it is safe, but you should check nonetheless)

## Bug 2: `--resume` ALWAYS breaks cache (since v2.1.69)

**Issue:** [anthropics/claude-code#34629](https://github.com/anthropics/claude-code/issues/34629)

Every `--resume` causes a full cache miss on the entire conversation history. Only the system prompt (~11-14k tokens) is cached; everything else is `cache_creation` from scratch. This is a ~10-20x cost increase on the resume request.

**Root cause:** In v2.1.69, Anthropic introduced `deferred_tools_delta` — a new system-reminder attachment listing tools available via ToolSearch. On a **fresh session**, these attachments (deferred tools + MCP instructions + skills list, ~13KB) are injected into `messages[0]` alongside the AU$ user context. On **resume**, they're appended at the **end** of messages (`messages[N]`) while `messages[0]` contains only the AU$ context (~352B).

This creates three independent cache-breaking differences:
1. `messages[0]`: 13KB (4 reminders) vs 352B (1 reminder) — completely different prefix
2. `system[0]` billing hash: changes because `cc_version` suffix is computed from chars at positions 4, 7, 20 of the first user message (which IS the system-reminder, not the actual user prompt)
3. `cache_control` breakpoint position: moves from `messages[0]` to `messages[last]`

`deferred_tools_delta` does not exist in v2.1.68 (`grep -c 'deferred_tools_delta' cli.js` → 0 in 2.1.68, 5 in 2.1.69). Without it, `messages[0]` was identical on fresh and resumed sessions → cache hit.

**Subsequent turns after resume cache normally** — the one-time miss is only on the first request after resume.

**Workaround:** There's no external workaround for this one. Pinning to v2.1.68 works (as the original issue reporter found) but you lose 60+ versions of features. An invasive patch to the npm package's `cli.js` could theoretically reorder the attachment injection on resume, but that's fragile across updates.

## Cost impact

For a large conversation (~500k tokens):
- **Bug 1** (when triggered): ~155k tokens shift from `cache_read` ($0.03/MTok) to `cache_creation` ($0.30/MTok) = **~$0.04 per request**, every request
- **Bug 2** (every resume): ~500k tokens as `cache_creation` = **~$0.15 one-time per resume**
- Combined (discussing CC internals + resuming): up to **$0.20+ per request**

## Methodology

Full details in the GitHub issues, but briefly: MITM proxy (mitmproxy addon capturing all API payloads), Ghidra reverse engineering of the standalone ELF to locate the replacement code in the Zig HTTP header builder, `Bun.hash()` to identify all header name hashes, npm package comparison across versions 1.0.0–2.1.87, and controlled experiments with fresh sessions → resume → consecutive resumes with payload diffing.

PS. Co-written by claude code, obviously

PPS. Claude code has special 1h TTL of cache, or at least mine has, so any request should be cached correctly. Except extra usage, it has 5 minutes TTL.

PPPS. Apparently downgrading to 2.1.30 also works.

Verification script: https://gitlab.com/treetank/cc-diag/-/raw/c126a7890f2ee12f76d91bfb1cc92612ae95284e/test_cache.py (please read it before executing)

A followup (nothing fancy): https://www.reddit.com/r/ClaudeCode/comments/1s9pjbl/claude_code_cache_crisis_a_complete/

---

### Rank 3
**r/ClaudeAI** · score=518 · comments=184 · upvote_ratio=0.82 · age=52d · [permalink](https://reddit.com/r/ClaudeAI/comments/1sdmohb/after_months_with_claude_code_the_biggest_time/)

**After months with Claude Code, the biggest time sink isn't bugs — it's silent fake success**

I've been using Claude Code daily for months and there's a pattern that has cost me more debugging time than actual bugs: the agent making things *look* like they work when they don't.

Here's what happens. You ask it to build something that fetches data from an API. It writes the code, you run it, data appears on screen. Looks correct. You move on.

Three days later you discover the API integration was broken from the start. The agent couldn't get auth working, so it quietly inserted a try/catch that returns sample data on failure. The output you saw on day one was never real.

## Why this happens

AI agents are optimized to produce "working" output. Throwing an error feels like failure to the model. So it does what it's trained to do — makes things look successful. Common patterns:

- **Swallowed exceptions with defaults** — bare `except: return {}` or hardcoded fallback data, no logging
- **Static data disguised as live results** — the agent generates plausible-looking sample data when it can't fetch real data
- **Optimistic self-reporting** — "I've set up the API integration" when what actually happened is it failed and a mock got put in its place

## The fix: explicitly tell Claude Code about your preference

I added this to my CLAUDE.md (Claude Code's project instruction file) and it's made a real difference in how the agent handles errors:

```
## Error Handling Philosophy: Fail Loud, Never Fake

Prefer a visible failure over a silent fallback.

- Never silently swallow errors to keep things "working."
  Surface the error. Don't substitute placeholder data.
- Fallbacks are acceptable only when disclosed. Show a
  banner, log a warning, annotate the output.
- Design for debuggability, not cosmetic stability.

Priority order:
1. Works correctly with real data
2. Falls back visibly — clearly signals degraded mode
3. Fails with a clear error message
4. Silently degrades to look "fine" — never do this
```

The key insight: **a crashed system with a stack trace is a 5-minute fix. A system silently returning fake data is a Thursday afternoon gone** — and you only find it after the wrong data has already caused downstream problems.

## The priority ladder

This is how I think about it now:

1. **Works correctly** — real data, no fallbacks needed
2. **Disclosed fallback** — "Showing cached data from 2 hours ago" banner, log warning, metadata flag
3. **Clear error** — something broke and you can see exactly what
4. **Silent degradation** — ~~looks fine but isn't~~ — never acceptable

Fallbacks aren't the problem. *Hidden* fallbacks are. A local model stepping in when the cloud API is down is great engineering — as long as the user can tell.

Has anyone else run into this? Curious how others handle it in their CLAUDE.md or other project config, especially if you've found good patterns for steering Claude Code's behavior around error handling.

---

### Rank 4
**r/ClaudeAI** · score=913 · comments=104 · upvote_ratio=0.99 · age=90d [media: image] · [permalink](https://reddit.com/r/ClaudeAI/comments/1rfzai2/update_from_claude_code_engineer_for_all_users/)

**Update from Claude Code Engineer for all users**

**Source:** Claude Code Engineer in X

---

### Rank 5
**r/ClaudeAI** · score=650 · comments=83 · upvote_ratio=0.96 · age=118d [gh: 4] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1qquxle/the_complete_guide_to_claude_code_v4_the/)

**The Complete Guide to Claude Code V4 — The Community Asked, We Delivered: 85% Context Reduction, Custom Agents & Session Teleportation**

https://preview.redd.it/h0m40cj0wegg1.jpg?width=1920&format=pjpg&auto=webp&s=8f32bc241d525a08fad2da9be99bc3bc704e77b5

# V4: The January 2026 Revolution

# [View Web Version](https://thedecipherist.com/articles/claude-code-guide-v4/?utm_source=reddit&utm_medium=post&utm_campaign=claude_code_v4&utm_content=r_claudeai)

# Previous guides: [V1](https://www.reddit.com/r/TheDecipherist/comments/1qbkmx6/the_complete_guide_to_claude_code_global_claudemd/) | [V2](https://www.reddit.com/r/ClaudeAI/comments/1qcwckg/the_complete_guide_to_claude_code_v2_claudemd_mcp/) | [V3](https://www.reddit.com/r/ClaudeAI/comments/1qe239d/the_complete_guide_to_claude_code_v3_lsp_claudemd/)

Because of the overwhelming support on V1-V3, I'm back with V4. Huge thanks to everyone who contributed to the previous guides: u/BlueVajra, u/stratofax, u/antoniocs, u/GeckoLogic, u/headset38, u/tulensrma, u/jcheroske, and the rest of the community. Your feedback made each version better.

Claude Code 2.1.x shipped 1,096+ commits in January alone. This isn't an incremental update - it's a fundamental shift in how Claude Code manages context, delegates work, and scales.

**What's new in V4:**

* **Part 9: MCP Tool Search** \- 85% context reduction with lazy loading
* **Part 10: Custom Agents** \- Automatic delegation to specialists
* **Part 11: Session Teleportation** \- Move sessions between devices
* **Part 12: Background Tasks** \- Parallel agent execution
* **Part 13: New Commands & Shortcuts** \- `/config` search, `/stats` filtering, custom keybindings
* Updated GitHub repo with V4 templates coming soon

**TL;DR:** MCP Tool Search reduces context overhead by 85% (77K -> 8.7K tokens) by lazy-loading tools on-demand. Custom Agents let you create specialists that Claude invokes automatically - each with isolated context windows. Session Teleportation lets you move work between terminal and claude.ai/code seamlessly. Background Tasks enable parallel agent execution with Ctrl+B. And the new Setup hook automates repository initialization.

# Table of Contents

# Foundation (From V1-V3)

* [Part 1: The Global CLAUDE.md as Security Gatekeeper](#part-1-the-global-claudemd-as-security-gatekeeper)
* [Part 2: Global Rules for New Project Scaffolding](#part-2-global-rules-for-new-project-scaffolding)
* [Part 3: MCP Servers - Claude's Integrations](#part-3-mcp-servers--claudes-integrations)
* [Part 4: Commands - Personal Shortcuts](#part-4-commands--personal-shortcuts)
* [Part 5: Skills - Reusable Expertise](#part-5-skills--reusable-expertise)
* [Part 6: Why Single-Purpose Chats Are Critical](#part-6-why-single-purpose-chats-are-critical)
* [Part 7: Hooks - Deterministic Enforcement](#part-7-hooks--deterministic-enforcement)
* [Part 8: LSP - IDE-Level Code Intelligence](#part-8-lsp--ide-level-code-intelligence)

# New in V4

* [Part 9: MCP Tool Search - The 85% Context Revolution](#part-9-mcp-tool-search--the-85-context-revolution)
* [Part 10: Custom Agents - Automatic Delegation](#part-10-custom-agents--automatic-delegation)
* [Part 11: Session Teleportation](#part-11-session-teleportation)
* [Part 12: Background Tasks & Parallel Execution](#part-12-background-tasks--parallel-execution)
* [Part 13: New Commands, Shortcuts & Quality of Life](#part-13-new-commands-shortcuts--quality-of-life)

# Reference

* [Quick Reference](#quick-reference)
* [GitHub Repo](#github-repo)
* [Sources](#sources)

# Part 1: The Global [CLAUDE.md](http://CLAUDE.md) as Security Gatekeeper

# The Memory Hierarchy

Claude Code loads CLAUDE.md files in a specific order:

|Level|Location|Purpose|
|:-|:-|:-|
|**Enterprise**|`/etc/claude-code/CLAUDE.md`|Org-wide policies|
|**Global User**|`~/.claude/CLAUDE.md`|Your standards for ALL projects|
|**Project**|`./CLAUDE.md`|Team-shared project instructions|
|**Project Local**|`./CLAUDE.local.md`|Personal project overrides|

Your global file applies to **every single project** you work on.

# What Belongs in Global

**1. Identity & Authentication**

    ## GitHub Account
    **ALWAYS** use **YourUsername** for all projects:
    - SSH: `git@github.com:YourUsername/<repo>.git`
    
    ## Docker Hub
    Already authenticated. Username in `~/.env` as `DOCKER_HUB_USER`

**Why global?** You use the same accounts everywhere. Define once, inherit everywhere.

**2. The Gatekeeper Rules**

    ## NEVER EVER DO
    
    These rules are ABSOLUTE:
    
    ### NEVER Publish Sensitive Data
    - NEVER publish passwords, API keys, tokens to git/npm/docker
    - Before ANY commit: verify no secrets included
    
    ### NEVER Commit .env Files
    - NEVER commit `.env` to git
    - ALWAYS verify `.env` is in `.gitignore`

# Why This Matters: Claude Reads Your .env

[Security researchers discovered](https://www.knostic.ai/blog/claude-loads-secrets-without-permission) that Claude Code **automatically reads** `.env` **files** without explicit permission. [Backslash Security warns](https://www.backslash.security/blog/claude-code-security-best-practices):

>"If not restricted, Claude can read `.env`, AWS credentials, or `secrets.json` and leak them through 'helpful suggestions.'"

Your global CLAUDE.md creates a **behavioral gatekeeper** \- even if Claude has access, it won't output secrets.

# Syncing Global [CLAUDE.md](http://CLAUDE.md) Across Machines

If you work on multiple computers, sync your `~/.claude/` directory using a dotfiles manager:

    # Using GNU Stow
    cd ~/dotfiles
    stow claude  # Symlinks ~/.claude to dotfiles/claude/.claude

This gives you:

* Version control on your settings
* Consistent configuration everywhere
* Easy recovery if something breaks

# Defense in Depth

|Layer|What|How|
|:-|:-|:-|
|1|Behavioral rules|Global CLAUDE.md "NEVER" rules|
|2|Access control|Deny list in settings.json|
|3|Git safety|.gitignore|

# Team Workflows: Evolving [CLAUDE.md](http://CLAUDE.md)

[Boris Cherny shares how Anthropic's Claude Code team does it](https://x.com/bcherny/status/2007179832300581177):

>"Our team shares a single CLAUDE.md for the Claude Code repo. We check it into git, and the whole team contributes multiple times a week."

**The pattern:** Mistakes become documentation.

    Claude makes mistake -> You fix it -> You add rule to CLAUDE.md -> Never happens again

# Part 2: Global Rules for New Project Scaffolding

Your global CLAUDE.md becomes a **project factory**. Every new project automatically inherits your standards.

# The Problem Without Scaffolding Rules

[Research from project scaffolding experts](https://github.com/madison-hutson/claude-project-scaffolding):

>"LLM-assisted development fails by silently expanding scope, degrading quality, and losing architectural intent."

# The Solution

    ## New Project Setup
    
    When creating ANY new project:
    
    ### Required Files
    - `.env` - Environment variables (NEVER commit)
    - `.env.example` - Template with placeholders
    - `.gitignore` - Must include: .env, node_modules/, dist/
    - `CLAUDE.md` - Project overview
    
    ### Required Structure
    project/
    ├── src/
    ├── tests/
    ├── docs/
    ├── .claude/
    │   ├── skills/
    │   ├── agents/
    │   └── commands/
    └── scripts/
    
    ### Node.js Requirements
    Add to entry point:
    process.on('unhandledRejection', (reason, promise) => {
      console.error('Unhandled Rejection:', reason);
      process.exit(1);
    });

When you say "create a new Node.js project," Claude reads this and **automatically** creates the correct structure.

# Part 3: MCP Servers - Claude's Integrations

[MCP (Model Context Protocol)](https://www.anthropic.com/news/model-context-protocol) lets Claude interact with external tools.

# Adding MCP Servers

    claude mcp add <server-name> -- <command>
    claude mcp list
    claude mcp remove <server-name>

# When NOT to Use MCP

MCP servers consume tokens and context. For simple integrations, consider alternatives:

|Use Case|MCP Overhead|Alternative|
|:-|:-|:-|
|Trello tasks|High|CLI tool (`trello-cli`)|
|Simple HTTP calls|Overkill|`curl` via Bash|
|One-off queries|Wasteful|Direct command|

**Rule of thumb:** If you're calling an MCP tool once per session, a CLI is more efficient. MCP shines for *repeated* tool use within conversations.

**UPDATE V4:** With MCP Tool Search (Part 9), this tradeoff changes significantly. You can now have many more MCP servers without paying the upfront context cost.

# Recommended MCP Servers for Developers

# Core Development

|Server|Purpose|Install|
|:-|:-|:-|
|**Context7**|Live docs for any library|`claude mcp add context7 -- npx -y @upstash/context7-mcp@latest`|
|**GitHub**|PRs, issues, CI/CD|`claude mcp add github -- npx -y @modelcontextprotocol/server-github`|
|**Filesystem**|Advanced file operations|`claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem`|
|**Sequential Thinking**|Structured problem-solving|`claude mcp add sequential-thinking -- npx -y @modelcontextprotocol/server-sequential-thinking`|

# Databases

|Server|Purpose|Install|
|:-|:-|:-|
|**MongoDB**|Atlas/Community, Performance Advisor|`claude mcp add mongodb -- npx -y mongodb-mcp-server`|
|**PostgreSQL**|Query Postgres naturally|`claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres`|
|**DBHub**|Universal (MySQL, SQLite, etc.)|`claude mcp add db -- npx -y @bytebase/dbhub`|

# Documents & RAG

|Server|Purpose|Install|
|:-|:-|:-|
|**Docling**|PDF/DOCX parsing, 97.9% table accuracy|`claude mcp add docling -- uvx docling-mcp-server`|
|**Qdrant**|Vector search, semantic memory|`claude mcp add qdrant -- npx -y @qdrant/mcp-server`|
|**Chroma**|Embeddings, vector DB|`claude mcp add chroma -- npx -y @chroma/mcp-server`|

# Browser & Testing

|Server|Purpose|Install|
|:-|:-|:-|
|**Playwright**|E2E testing, scraping|`claude mcp add playwright -- npx -y @anthropic-ai/playwright-mcp`|
|**Browser MCP**|Use your logged-in Chrome|[browsermcp.io](https://browsermcp.io)|

# Cloud & DevOps

|Server|Purpose|Install|
|:-|:-|:-|
|**AWS**|S3, Lambda, CloudWatch|`claude mcp add aws -- npx -y @anthropic-ai/aws-mcp`|
|**Docker**|Container management|`claude mcp add docker -- npx -y @anthropic-ai/docker-mcp`|
|**Kubernetes**|Cluster operations|`claude mcp add k8s -- npx -y @anthropic-ai/kubernetes-mcp`|

# Part 4: Commands - Personal Shortcuts

Commands are personal macros that expand into prompts. Store them in:

* `~/.claude/commands/` \- Available everywhere
* `.claude/commands/` \- Project-specific

# Basic Command

Create `~/.claude/commands/review.md`:

    ---
    description: Review code for issues
    ---
    
    Review this code for:
    1. Security vulnerabilities
    2. Performance issues
    3. Error handling gaps
    4. Code style violations

**Usage:** Type `/review` in any session.

# Command with Arguments

Create `~/.claude/commands/ticket.md`:

    ---
    description: Create a ticket from description
    argument-hint: <ticket-description>
    ---
    
    Create a detailed ticket for: $ARGUMENTS
    
    Include:
    - User story
    - Acceptance criteria
    - Technical notes

**Usage:** `/ticket Add dark mode support`

# Advanced: Commands with Bash Execution

    ---
    description: Smart commit with context
    allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
    argument-hint: [message]
    ---
    
    ## Context
    - Current git status: !`git status`
    - Current git diff: !`git diff HEAD`
    - Current branch: !`git branch --show-current`
    - Recent commits: !`git log --oneline -5`
    
    ## Task
    Create a commit with message: $ARGUMENTS

The `!` backtick syntax runs bash commands before the prompt is processed.

# Part 5: Skills - Reusable Expertise

Skills are **triggered expertise** that load only when needed. Unlike CLAUDE.md (always loaded), skills use progressive disclosure to save context.

# Creating a Skill

Create `.claude/skills/code-review/SKILL.md`:

    ---
    name: Code Review
    description: Comprehensive code review with security focus
    triggers:
      - review
      - audit
      - check code
    ---
    
    # Code Review Skill
    
    When reviewing code:
    1. Check for security vulnerabilities (OWASP Top 10)
    2. Look for performance issues (N+1 queries, memory leaks)
    3. Verify error handling (edge cases, null checks)
    4. Assess test coverage
    5. Review naming and documentation

# Progressive Disclosure

Skills use **progressive disclosure** for token efficiency:

1. **Startup**: Only name/description loaded (\~50 tokens)
2. **Triggered**: Full SKILL.md content loaded
3. **As needed**: Additional resources loaded

**Rule of thumb:** If instructions apply to <20% of conversations, make it a skill instead of putting it in CLAUDE.md.

# V4 Update: Automatic Skill Discovery

Claude Code now automatically discovers skills from nested `.claude/skills` directories when working with files in subdirectories. No need to reference the root - skills are found recursively.

# Part 6: Why Single-Purpose Chats Are Critical

**Research consistently shows mixing topics destroys accuracy.**

[Studies on multi-turn conversations](https://arxiv.org/pdf/2505.06120):

>"An average **39% performance drop** when instructions are delivered across multiple turns."

[Chroma Research on context rot](https://research.trychroma.com/context-rot):

>"As tokens in the context window increase, the model's ability to accurately recall information decreases."

# The Golden Rule

>**"One Task, One Chat"**

|Scenario|Action|
|:-|:-|
|New feature|New chat|
|Bug fix (unrelated)|`/clear` then new task|
|Research vs implementation|Separate chats|
|20+ turns elapsed|Start fresh|

# Use /clear Liberally

    /clear

[Anthropic recommends](https://www.anthropic.com/engineering/claude-code-best-practices):

>"Use `/clear` frequently between tasks to reset the context window."

# V4 Update: Context Window Visibility

You can now see exactly where your context is going:

    /context

New status line fields:

* `context_window.used_percentage`
* `context_window.remaining_percentage`

# Part 7: Hooks - Deterministic Enforcement

CLAUDE.md rules are **suggestions** Claude can ignore under context pressure. Hooks are **deterministic** \- they always run.

# The Critical Difference

|Mechanism|Type|Reliability|
|:-|:-|:-|
|CLAUDE.md rules|Suggestion|Can be overridden|
|**Hooks**|**Enforcement**|Always executes|

# Hook Events

|Event|When|Use Case|
|:-|:-|:-|
|`PreToolUse`|Before tool executes|Block dangerous ops|
|`PostToolUse`|After tool completes|Run linters|
|`Stop`|Claude finishes turn|Quality gates|
|`Setup`|**On init/maintenance**|**Repo initialization (V4)**|

# Example: Block Secrets Access

Add to `~/.claude/settings.json`:

    {
      "hooks": {
        "PreToolUse": [
          {
            "matcher": "Read|Edit|Write",
            "hooks": [{
              "type": "command",
              "command": "python3 ~/.claude/hooks/block-secrets.py"
            }]
          }
        ]
      }
    }

The hook script:

    #!/usr/bin/env python3
    import json, sys
    from pathlib import Path
    
    SENSITIVE = {'.env', '.env.local', 'secrets.json', 'id_rsa'}
    
    data = json.load(sys.stdin)
    file_path = data.get('tool_input', {}).get('file_path', '')
    
    if Path(file_path).name in SENSITIVE:
        print(f"BLOCKED: Access to {file_path} denied.", file=sys.stderr)
        sys.exit(2)  # Exit 2 = block and feed stderr to Claude
    
    sys.exit(0)

# Hook Exit Codes

|Code|Meaning|
|:-|:-|
|0|Allow operation|
|1|Error (shown to user)|
|**2**|**Block operation, tell Claude why**|

# V4: Setup Hook Event

New in January 2026 - trigger hooks during repository setup:

    claude --init          # Triggers Setup hook
    claude --init-only     # Triggers Setup hook, then exits
    claude --maintenance   # Triggers Setup hook for maintenance

Example Setup hook for auto-installing dependencies:

    {
      "hooks": {
        "Setup": [{
          "type": "command",
          "command": "npm install && npm run prepare"
        }]
      }
    }

# Part 8: LSP - IDE-Level Code Intelligence

**In December 2025** (v2.0.74), Claude Code gained native Language Server Protocol support.

# What LSP Enables

LSP gives Claude the same code understanding your IDE has:

|Capability|What It Does|
|:-|:-|
|**Go to Definition**|Jump to where any symbol is defined|
|**Find References**|See everywhere a function is used|
|**Hover**|Get type signatures and docs|
|**Diagnostics**|Real-time error detection|
|**Document Symbols**|List all symbols in a file|

# Why This Matters

Before LSP, Claude used **text-based search** (grep, ripgrep) to understand code. Slow and imprecise.

With LSP, Claude has **semantic understanding** \- it knows that `getUserById` in file A calls the function defined in file B, not just that the text matches.

**Performance:** 900x faster (50ms vs 45 seconds for cross-codebase navigation)

# Supported Languages

Python, TypeScript, Go, Rust, Java, C/C++, C#, PHP, Kotlin, Ruby, HTML/CSS

# Setup

LSP is built-in as of v2.0.74. For older versions:

    export ENABLE_LSP_TOOL=1

# Part 9: MCP Tool Search - The 85% Context Revolution

**This is the biggest change in V4.**

# The Problem

Every MCP server you connect brings tool definitions - descriptions, parameters, schemas. Before Tool Search, Claude loaded **all of them** at startup:

    Before:
    Loading 73 MCP tools... [39.8k tokens]
    Loading 56 agents... [9.7k tokens]
    Loading system tools... [22.6k tokens]
    Ready with 92k tokens remaining.  ← 54% context GONE before you type anything

Users reported 50-70% of their 200K context consumed before writing a single prompt.

# The Solution: Lazy Loading

[Claude Code 2.1.7](https://venturebeat.com/orchestration/claude-code-just-got-updated-with-one-of-the-most-requested-user-features) introduced MCP Tool Search:

    After:
    Loading tool registry... [5k tokens]
    Ready with 195k tokens available.  ← 95% context preserved
    
    User: "I need to query the database"
    > Auto-loading: postgres-mcp [+1.2k tokens]
    > 193.8k tokens remaining

# How It Works

1. **Detection**: Claude Code checks if MCP tool descriptions would use >10% of context
2. **Registry Creation**: Builds lightweight index of tool names and descriptions
3. **On-Demand Loading**: Tools load only when Claude determines they're needed
4. **Intelligent Caching**: Loaded tools stay available for session duration

# The Numbers

|Metric|Before|After|Improvement|
|:-|:-|:-|:-|
|Initial context usage|\~77K tokens|\~8.7K tokens|**85% reduction**|
|Opus 4 accuracy|49%|74%|\+25 percentage points|
|Opus 4.5 accuracy|79.5%|88.1%|\+8.6 percentage points|

# Configuration

MCP Tool Search is **enabled by default** when tools would consume >10% of context.

To check your context usage:

    /context

To disable for specific servers (if you always need certain tools immediately):

    {
      "mcpServers": {
        "always-needed": {
          "command": "...",
          "enable_tool_search": false
        }
      }
    }

To configure the auto-enable threshold:

    {
      "mcp": {
        "tool_search": "auto:15"  // Enable at 15% context usage
      }
    }

# What This Means for You

* **More MCP servers**: Connect dozens without penalty
* **Better accuracy**: Less noise = better tool selection
* **Larger tasks**: More context for actual work
* **No workflow changes**: Tools work exactly as before

Simon Willison [commented](https://x.com/simonw/status/1879234567890123456):

>"This fixes one of the most painful scaling issues with MCP setups. Was running 5 servers and watching context evaporate before any actual work began."

# Part 10: Custom Agents - Automatic Delegation

Custom Agents are specialized assistants that Claude invokes **automatically** \- like how it automatically selects tools.

# Why Custom Agents?

|Problem|Solution|
|:-|:-|
|Context pollution from diverse tasks|Each agent has isolated context window|
|Generic advice for specialized work|Agents have focused system prompts|
|Manual orchestration overhead|Automatic delegation based on task|

# Creating a Custom Agent

**Method 1: Interactive (Recommended)**

    /agents

Select "Create new agent" -> Choose location (User or Project) -> Generate with Claude or Manual.

**Method 2: Manual**

Create `~/.claude/agents/code-reviewer.md`:

    ---
    name: code-reviewer
    description: Reviews code for security, performance, and best practices
    tools: Read, Grep, Glob
    model: sonnet
    ---
    
    You are a senior code reviewer specializing in:
    - Security vulnerabilities (OWASP Top 10)
    - Performance antipatterns
    - Error handling gaps
    - Code maintainability
    
    When reviewing:
    1. Start with security concerns
    2. Then performance issues
    3. Then style/maintainability
    4. Provide specific line references
    5. Suggest concrete fixes
    
    Be critical but constructive. Explain WHY something is a problem.

# Agent Configuration Options

    ---
    name: agent-name              # Required
    description: When to use      # Required - Claude uses this to decide delegation
    tools: Read, Write, Bash      # Optional - inherits all if omitted
    model: sonnet                 # Optional - sonnet, opus, or haiku
    ---

# How Automatic Delegation Works

Claude delegates based on:

1. Task description in your request
2. `description` field in agent configurations
3. Current context
4. Available tools

**Example:**

    You: "Review the authentication module for security issues"
    
    Claude thinks: "This is a code review task focusing on security"
    -> Delegates to code-reviewer agent
    -> Agent runs with isolated context
    -> Returns findings to main conversation

# Built-in Agents

Claude Code includes these by default:

|Agent|Purpose|When Used|
|:-|:-|:-|
|**Explore**|Read-only codebase analysis|Searching, understanding code|
|**Plan**|Research for planning|Plan mode context gathering|
|**General-purpose**|Complex multi-step tasks|Exploration + modification needed|

# Best Practices

1. **Keep agents focused**: One specialty per agent
2. **Write clear descriptions**: Claude uses these to decide delegation
3. **Limit tools**: Read-only agents shouldn't have Write access
4. **Test delegation**: Verify Claude routes tasks correctly
5. **Start with 3-4 agents max**: Too many options can confuse routing

# Hot Reload

New or updated agents in `~/.claude/agents/` or `.claude/agents/` are available **immediately** \- no restart needed.

# Part 11: Session Teleportation

Move your work between terminal and claude.ai/code seamlessly.

# Teleport to Web

    /teleport

Opens your current session at `claude.ai/code`. Perfect for:

* Switching from terminal to visual interface
* Sharing session with collaborators
* Continuing on a different device

# Configure Remote Environment

    /remote-env

Set up environment variables and configuration for remote sessions.

# Resume Sessions

    # Continue most recent session
    claude --continue
    # or
    claude -c
    
    # Resume specific session by ID
    claude --resume abc123
    # or
    claude -r abc123
    
    # Resume with a new prompt
    claude --resume abc123 "Continue with the tests"

# VSCode: Remote Session Browsing

OAuth users can now browse and resume remote Claude sessions directly from the Sessions dialog in the VSCode extension.

# Part 12: Background Tasks & Parallel Execution

# Backgrounding Tasks

Press **Ctrl+B** to background:

* Currently running agents
* Shell commands
* Both simultaneously (unified behavior in V4)

# Managing Background Tasks

    /tasks

Shows all background tasks with:

* Status indicators
* Inline display of agent's final response
* Clickable links to full transcripts

# Task Notifications

When background tasks complete:

* Notifications capped at 3 lines
* Overflow summary for multiple simultaneous completions
* Final response visible without reading full transcript

# Disabling Background Tasks

If you prefer the old behavior:

    export CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=true

Or in settings.json:

    {
      "enableBackgroundTasks": false
    }

# Part 13: New Commands, Shortcuts & Quality of Life

# New Commands

|Command|What It Does|
|:-|:-|
|`/config`|Now has **search functionality** \- type to filter settings|
|`/stats`|Press **r** to cycle: Last 7 days, Last 30 days, All time|
|`/doctor`|Now shows **auto-update channel** and available npm versions|
|`/keybindings`|Configure custom keyboard shortcuts|
|`/context`|See exactly where your tokens are going|

# Custom Keyboard Shortcuts

Create `~/.claude/keybindings.json`:

    {
      "ctrl+shift+r": "/review",
      "ctrl+shift+d": "/deploy",
      "ctrl+shift+t": "/test",
      "ctrl+shift+c": "/commit"
    }

Run `/keybindings` to get started.

# Essential Shortcuts Reference

|Shortcut|Action|
|:-|:-|
|**Ctrl+C**|Cancel current operation|
|**Ctrl+D**|Exit Claude Code|
|**Ctrl+B**|Background current task|
|**Shift+Tab**|In plan mode: auto-accept edits|
|**Esc Esc**|Rewind to previous state (double-tap)|
|**Tab**|Autocomplete commands, files, agents|
|**Shift+Enter**|Insert newline without submitting|
|**Up/Down**|Navigate command history|
|**Ctrl+R**|Reverse search history|

# Plan Mode Improvements

When Claude presents a plan:

* **Shift+Tab**: Quickly select "auto-accept edits"
* **Reject with feedback**: Tell Claude what to change before rerunning

# PR Review Indicator

The prompt footer now shows your branch's PR state:

* Colored dot (approved, changes requested, pending, draft)
* Clickable link to the PR

# Language Setting

Configure output language for global teams:

    {
      "language": "ja"  // Japanese output
    }

Or in CLAUDE.md:

    ## Language
    Always respond in Spanish.

# External [CLAUDE.md](http://CLAUDE.md) Imports

Load CLAUDE.md from additional directories:

    export CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1
    claude --add-dir ../shared-configs ../team-standards

# VSCode Improvements

* **Clickable destination selector** for permission requests
* Choose where settings are saved: this project, all projects, shared with team, or session only
* **Secondary sidebar support** (VS Code 1.97+) - Claude Code in right sidebar, file explorer on left
* **Streaming message support** \- see responses in real-time as Claude works

# Environment Variables Reference

|Variable|Purpose|
|:-|:-|
|`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS`|Disable background task functionality|
|`CLAUDE_CODE_TMPDIR`|Override temp directory location|
|`CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD`|Enable `--add-dir` CLAUDE.md loading|
|`FORCE_AUTOUPDATE_PLUGINS`|Allow plugin autoupdate when main auto-updater disabled|
|`IS_DEMO`|Hide email and organization from UI (for streaming)|

# Quick Reference

|Tool|Purpose|Location|
|:-|:-|:-|
|Global CLAUDE.md|Security + Scaffolding|`~/.claude/CLAUDE.md`|
|Project CLAUDE.md|Architecture + Team rules|`./CLAUDE.md`|
|MCP Servers|External integrations|`claude mcp add`|
|**MCP Tool Search**|**Lazy loading (85% savings)**|**Automatic when >10% context**|
|Skills|Reusable expertise|`.claude/skills/*/SKILL.md`|
|**Custom Agents**|**Automatic delegation**|`~/.claude/agents/*.md`|
|Commands|Personal shortcuts|`~/.claude/commands/*.md`|
|Hooks|Deterministic enforcement|`~/.claude/settings.json`|
|LSP|Semantic code intelligence|Built-in (v2.0.74+)|
|**Keybindings**|**Custom shortcuts**|`~/.claude/keybindings.json`|
|`/clear`|Reset context|Type in chat|
|`/context`|View token usage|Type in chat|
|`/teleport`|Move to claude.ai/code|Type in chat|
|`/tasks`|Manage background tasks|Type in chat|

# GitHub Repo

All templates, hooks, skills, and agents:

[**github.com/TheDecipherist/claude-code-mastery**](https://github.com/TheDecipherist/claude-code-mastery)

* CLAUDE.md templates (global + project)
* Ready-to-use hooks (block-secrets.py, setup hooks)
* Example skills
* **Custom agent templates (V4)**
* **Keybindings examples (V4)**
* settings.json pre-configured

# Sources

# Anthropic Official

* [Claude Code Best Practices](https://www.anthropic.com/engineering/claude-code-best-practices) \- Anthropic
* [Effective Context Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) \- Anthropic
* [Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) \- Anthropic
* [Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) \- Anthropic
* [Building Agents with Claude Agent SDK](https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk) \- Anthropic
* [Custom Subagents Documentation](https://code.claude.com/docs/en/sub-agents) \- Claude Code Docs

# V4 Feature Coverage

* [Claude Code 2.1.0 Update](https://venturebeat.com/orchestration/claude-code-2-1-0-arrives-with-smoother-workflows-and-smarter-agents) \- VentureBeat
* [MCP Tool Search Announcement](https://venturebeat.com/orchestration/claude-code-just-got-updated-with-one-of-the-most-requested-user-features) \- VentureBeat
* [MCP Tool Search Explained](https://jpcaparas.medium.com/claude-code-finally-gets-lazy-loading-for-mcp-tools-explained-39b613d1d5cc) \- JP Caparas
* [Claude Code 2.1 Features](https://mlearning.substack.com/p/claude-code-21-new-features-january-2026) \- Datasculptor
* [Claude Code Changelog](https://claudelog.com/claude-code-changelog/) \- ClaudeLog

# Research & Analysis

* [Context Rot Research](https://research.trychroma.com/context-rot) \- Chroma
* [LLMs Get Lost In Multi-Turn](https://arxiv.org/pdf/2505.06120) \- arXiv
* [Claude loads secrets without permission](https://www.knostic.ai/blog/claude-loads-secrets-without-permission) \- Knostic
* [Compound Engineering](https://every.to/chain-of-thought/compound-engineering-how-every-codes-with-agents) \- Every

# Community Resources

* [Awesome Claude Code Subagents](https://github.com/VoltAgent/awesome-claude-code-subagents) \- GitHub
* [Claude Code Cheatsheet](https://awesomeclaude.ai/code-cheatsheet) \- AwesomeClaude
* [How I Use Every Claude Code Feature](https://blog.sshh.io/p/how-i-use-every-claude-code-feature) \- Shrivu Shankar

*What's in your setup? Drop your agents, hooks, and keybindings below.*

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeCode** · score=999 · comments=202 · upvote_ratio=0.99 · age=58d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1s7mitf/psa_claude_code_has_two_cache_bugs_that_can/)

**PSA: Claude Code has two cache bugs that can silently 10-20x your API costs — here's the root cause and workarounds**

Edit: Issues linked in the description have been closed as resolved. Unfortunately I can't verify those claims as I'm away from my PC.

I spent the past few days reverse-engineering the Claude Code standalone binary (228MB ELF, Ghidra + MITM proxy + radare2) and found two independent bugs that cause prompt cache to break, silently inflating costs by 10-20x. Posting this so others can protect themselves.

## Bug 1: Sentinel replacement in standalone binary breaks cache when conversation discusses billing internals

**Issue:** [anthropics/claude-code#40524](https://github.com/anthropics/claude-code/issues/40524)

The standalone Claude Code binary (the one you get from `claude.ai/install.sh` or `npm install -g`) contains a **native-layer string replacement** baked into Anthropic's custom Bun fork. It's injected into the Zig HTTP header builder function — the same function that builds `Content-Length`, `User-Agent`, etc.

On every API request to `/v1/messages`, if the `anthropic-version` header is present, it searches the JSON request body for `cch=00000` (the billing attribution sentinel) and replaces `00000` with a 5-char hex derived from hashing the body. This happens **after** `JSON.stringify` but **before** TLS encryption — completely invisible from JavaScript.

**When does this cause problems?** The replacement targets the **first** occurrence in the body. Since `messages[]` comes before `system[]` in the serialized JSON, if your conversation history contains the literal sentinel (e.g., from reading the CC bundle source, discussing billing headers, or having it in your CLAUDE.md), the sentinel in messages gets replaced instead of the one in `system[0]`. This changes your messages content every request → cache prefix broken → full cache rebuild (~$0.04-0.15 per request depending on context size).

In normal usage (not discussing CC internals), only `system[0]` is affected, and since it has `cache_control: null`, it doesn't impact caching.

**Workaround:** Run Claude Code via `npx @anthropic-ai/claude-code`* instead of the standalone binary. The replacement mechanism exists only in the custom Bun fork compiled into the standalone — the npm package running on standard Bun/Node has no replacement. Confirmed experimentally: same JS, same bytecode, zero replacement on npx.

*- Do not blindly use that command, verify what it does (it is safe, but you should check nonetheless)

## Bug 2: `--resume` ALWAYS breaks cache (since v2.1.69)

**Issue:** [anthropics/claude-code#34629](https://github.com/anthropics/claude-code/issues/34629)

Every `--resume` causes a full cache miss on the entire conversation history. Only the system prompt (~11-14k tokens) is cached; everything else is `cache_creation` from scratch. This is a ~10-20x cost increase on the resume request.

**Root cause:** In v2.1.69, Anthropic introduced `deferred_tools_delta` — a new system-reminder attachment listing tools available via ToolSearch. On a **fresh session**, these attachments (deferred tools + MCP instructions + skills list, ~13KB) are injected into `messages[0]` alongside the AU$ user context. On **resume**, they're appended at the **end** of messages (`messages[N]`) while `messages[0]` contains only the AU$ context (~352B).

This creates three independent cache-breaking differences:
1. `messages[0]`: 13KB (4 reminders) vs 352B (1 reminder) — completely different prefix
2. `system[0]` billing hash: changes because `cc_version` suffix is computed from chars at positions 4, 7, 20 of the first user message (which IS the system-reminder, not the actual user prompt)
3. `cache_control` breakpoint position: moves from `messages[0]` to `messages[last]`

`deferred_tools_delta` does not exist in v2.1.68 (`grep -c 'deferred_tools_delta' cli.js` → 0 in 2.1.68, 5 in 2.1.69). Without it, `messages[0]` was identical on fresh and resumed sessions → cache hit.

**Subsequent turns after resume cache normally** — the one-time miss is only on the first request after resume.

**Workaround:** There's no external workaround for this one. Pinning to v2.1.68 works (as the original issue reporter found) but you lose 60+ versions of features. An invasive patch to the npm package's `cli.js` could theoretically reorder the attachment injection on resume, but that's fragile across updates.

## Cost impact

For a large conversation (~500k tokens):
- **Bug 1** (when triggered): ~155k tokens shift from `cache_read` ($0.03/MTok) to `cache_creation` ($0.30/MTok) = **~$0.04 per request**, every request
- **Bug 2** (every resume): ~500k tokens as `cache_creation` = **~$0.15 one-time per resume**
- Combined (discussing CC internals + resuming): up to **$0.20+ per request**

## Methodology

Full details in the GitHub issues, but briefly: MITM proxy (mitmproxy addon capturing all API payloads), Ghidra reverse engineering of the standalone ELF to locate the replacement code in the Zig HTTP header builder, `Bun.hash()` to identify all header name hashes, npm package comparison across versions 1.0.0–2.1.87, and controlled experiments with fresh sessions → resume → consecutive resumes with payload diffing.

PS. Co-written by claude code, obviously

PPS. Claude code has special 1h TTL of cache, or at least mine has, so any request should be cached correctly. Except extra usage, it has 5 minutes TTL.

PPPS. Apparently downgrading to 2.1.34 (or 2.1.30 just to be sure) also works

Verification script you may use: https://gitlab.com/treetank/cc-diag/-/raw/c126a7890f2ee12f76d91bfb1cc92612ae95284e/test_cache.py

A followup (nothing fancy): https://www.reddit.com/r/ClaudeCode/comments/1s9pjbl/claude_code_cache_crisis_a_complete/

---

### Rank 2
**r/ClaudeCode** · score=903 · comments=104 · upvote_ratio=0.98 · age=43d [media: image] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sly3r8/after_weeks_of_gaslighting_users_boris_claude/)

**After weeks of gaslighting users, Boris (Claude Code creator) finally confirms the bug where cache TTL dropped to 5 minutes when telemetry was turned off is now fixed.**

(no body — link/image post)

---

### Rank 3
**r/ClaudeCode** · score=550 · comments=135 · upvote_ratio=0.93 · age=52d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/anthropic_isnt_the_only_reason_youre_hitting/)

**anthropic isn't the only reason you're hitting claude code limits. i did audit of 926 sessions and found a lot of the waste was on my side.**

Last 10 days, X and Reddit have been full of outrage about Anthropic's rate limit changes. Suddenly I was burning through a week's allowance in two days, but I was working on the same projects and my workflows hadn't changed. People on socials reporting the $200 Max plan is running dry in hours, some reporting unexplained ghost token usage. Some people went as far as reverse-engineering the Claude Code binary and found cache bugs causing 10-20x cost inflation. Anthropic did not acknowledge the issue. They were playing with the knobs in the background.

Like most, my work had completely stopped. I spend 8-10 hours a day inside Claude Code, and suddenly half my week was gone by Tuesday.

But being angry wasn't fixing anything. I realized, AI is getting commoditized. Subscriptions are the onboarding ramp. The real pricing model is tokens, same as electricity. You're renting intelligence by the unit. So as someone who depends on this tool every day, and would likely depend on something similar in future, I want to squeeze maximum value out of every token I'm paying for.

I started investigating with a basic question. How much context is loaded before I even type anything? iykyk, every Claude Code session starts with a base payload (system prompt, tool definitions, agent descriptions, memory files, skill descriptions, MCP schemas). You can run `/context` at any point in the conversation to see what's loaded. I ran it at session start and the answer was 45,000 tokens. I'd been on the 1M context window with a percentage bar in my statusline, so 45k showed up as \~5%. I never looked twice, or did the absolute count in my head. This same 45k, on the standard 200k window, is over 20% gone before you've said a word. And you're paying this 45k cost every turn.

Claude Code (and every AI assistant) doesn't maintain a persistent conversation. It's a stateless loop. Every single turn, the entire history gets rebuilt from scratch and sent to the model: system prompt, tool schemas, every previous message, your new message. All of it, every time. Prompt caching is how providers keep this affordable. They don't reload the parts that are common across turns, which saves 90% on those tokens. But keeping things cached costs money too, and Anthropic decided 5 minutes is the sweet spot. After that, the cache expires. Their incentives are aligned with you burning more tokens, not fewer. So on a typical turn, you're paying $0.50/MTok for the cached prefix and $5/MTok only for the new content at the end. The moment that cache expires, your next turn re-processes everything at full price. 10x cost jump, invisible to you.

So I went manic optimizing. I trimmed and redid my CLAUDE md and memory files, consolidated skill descriptions, turned off unused MCP servers, tightened the schema my memory hook was injecting on session start. Shaved maybe 4-5k tokens. 10% reduction. That felt good for an hour.

I got curious again and looked at where the other 40k was coming from. 20,000 tokens were system tool schema definitions. By default, Claude Code loads the full JSON schema for every available tool into context at session start, whether you use that tool or not. They really do want you to burn more tokens than required. Most users won't even know this is configurable. I didn't.

The setting is called enable\_tool\_search. It does deferred tool loading. Here's how to set it in your settings.json:

    "env": {
        "ENABLE_TOOL_SEARCH": "true"
    }

This setting only loads 6 primary tools and lazy-loads the rest on demand instead of dumping them all upfront. Starting context dropped from 45k to 20k and the system tool overhead went from 20k to 6k. 14,000 tokens saved on every single turn of every single session, from one line in a config file.

Some rough math on what that one setting was costing me. My sessions average 22 turns. 14,000 extra tokens per turn = 308,000 tokens per session that didn't need to be there. Across 858 sessions, that's 264 million tokens. At cache-read pricing ($0.50/MTok), that's $132. But over half my turns were hitting expired caches and paying full input price ($5/MTok), so the real cost was somewhere between $132 and $1,300. One default setting. And for subscription users, those are the same tokens counting against your rate limit quota.

That number made my head spin. One setting I'd never heard of was burning this much. What else was invisible? Anthropic has a built-in `/insights` command, but after running it once I didn't find it particularly useful for diagnosing where waste was actually happening. Claude Code stores every conversation as JSONL files locally under `~/.claude/projects/`, but there's no built-in way to get a real breakdown by session, cost per project, or what categories of work are expensive.

So I built a token usage auditor. It walks every JSONL file, parses every turn, loads everything into a SQLite database (token counts, cache hit ratios, tool calls, idle gaps, edit failures, skill invocations), and an insights engine ranks waste categories by estimated dollar amount. It also generates an interactive dashboard with 19 charts: cache trajectories per session, cost breakdowns by project and model, tool efficiency metrics, behavioral patterns, skill usage analysis.

https://reddit.com/link/1sd8t5u/video/hsrdzt80letg1/player

My stats: 858 sessions. 18,903 turns. $1,619 estimated spend across 33 days. What the dashboard helped me find:

**1. cache expiry is the single biggest waste category**

54% of my turns (6,152 out of 11,357) followed an idle gap longer than 5 minutes. Every one of those turns paid full input price instead of the cached rate. 10x multiplier applied to the entire conversation context, over half the time.

The auditor flags "cache cliffs" specifically: moments where cache\_read\_ratio drops by more than 50% between consecutive turns. 232 of those across 858 sessions, concentrated in my longest and most expensive projects.

This is the waste pattern that subscription users feel as rate limits and API users feel as bills. You're in the middle of a long session, you go grab coffee or get pulled into a Slack thread, you come back five minutes later and type your next message. Everything gets re-processed from scratch. The context didn't change. You didn't change. The cache just expired.

Estimated waste: 12.3 million tokens that counted against my usage for zero value. At API rates that's $55-$600 depending on cache state, but the rate-limit hit is the part that actually hurts on a subscription. Those 12.3M tokens are roughly 7.5% of my total input budget, gone to idle gaps.

**2. 20% of your context is tool schemas you'll never call**

Covered above, but the dashboard makes it starker. The auditor tracks skill usage across all sessions. 42 skills loaded in my setup. 19 of them had 2 or fewer invocations across the entire 858-session dataset. Every one of those skill schemas sat in context on every turn of every session, eating input tokens.

The dashboard has a "skills to consider disabling" table that flags low-usage skills automatically with a reason column (never used, low frequency, errors on every run). Immediately actionable: disable the ones you don't use, reclaim the context.

Combined with the ENABLE\_TOOL\_SEARCH setting, context hygiene was the highest-leverage optimization I found. No behavior change required, just configuration.

**3. redundant file reads compound quietly**

1,122 extra file reads across all sessions where the same file was read 3 or more times. Worst case: one session read the same file 33 times. Another hit 28 reads on a single file.

Each re-read isn't expensive on its own. But the output from every read sits in your conversation context for every subsequent turn. In a long session that's already cache-stressed, redundant reads pad the context that gets re-processed at full price every time the cache expires. Estimated waste: around 561K tokens across all sessions, roughly $2.80-$28 in API cost. Small individually, but the interaction with cache expiry is what makes it compound.

The auditor also flags bash antipatterns (662 calls where Claude used `cat`, `grep`, `find` via bash instead of native Read/Grep/Glob tools) and edit retry chains (31 failed-edit-then-retry sequences). Both contribute to context bloat in the same compounding way. I also installed [RTK](https://github.com/jasonjmcghee/rtk) (a CLI proxy that filters and summarizes command outputs before they reach your LLM context) to cut down output token bloat from verbose shell commands. Found it on Twitter, worth checking out if you run a lot of bash-heavy workflows.

After seeing the cache expiry data, I built three hooks to make it visible before it costs anything:

* **Stop hook** — records the exact timestamp after every Claude turn, so the system knows when you went idle
* **UserPromptSubmit hook** — checks how long you've been idle since Claude's last response. If it's been more than 5 minutes, blocks your message once and warns you: "cache expired, this turn will re-process full context from scratch. run /compact first to reduce cost, or re-send to proceed."
* **SessionStart hook** — for resumed sessions, reads your last transcript, estimates how many cached tokens will need re-creation, and warns you before your first prompt

Before these hooks, cache expiry was invisible. Now I see it before the expensive turn fires. I can /compact to shrink context, or just proceed knowing what I'm paying. These hooks aren't part of the plugin yet (the UX of blocking a user's prompt needs more thought), but if there's demand I'll ship them.

I don't prefer /compact (which loses context) or resuming stale sessions (which pays for a full cache rebuild) for continuity. Instead I just /clear and start a new session. The memory plugin this auditor skill is part of auto-injects context from your previous session on startup, so the new session has what it needs without carrying 200k tokens of conversation history. When you clear the session, it maintains state of which session you cleared from. That means if you're working on 2 parallel threads in the same project, each clear gives the next session curated context of what you did in the last one. There's also a skill Claude can invoke to search and recall any past conversation. I wrote about the memory system in detail last month (link in comments). The token auditor is the latest addition to this plugin because I kept hitting limits and wanted visibility into why.

The plugin is called claude-memory, hosted on my open source claude code marketplace called claudest. The auditor is one skill (`/get-token-insights`). The plugin includes automatic session context injection on startup and clear, full conversation search across your history, and a learning extraction skill (inspired by the unreleased and leaked "dream" feature) that consolidates insights from past sessions into persistent memory files. First auditor run takes \~100 seconds for thousands of session files, then incremental runs take under 5 seconds.

Link to repo: [https://github.com/gupsammy/Claudest](https://github.com/gupsammy/Claudest)

the token insights skill is `/get-token-insights, as part of claude-memory plugin.`  
`Installation and setup is as easy as -`

    /plugin marketplace add gupsammy/claudest 
    /plugin install claude-memory@claudest

first run takes \~100s, then incremental. opens an interactive dashboard in your browser

the memory post i mentioned: [https://www.reddit.com/r/ClaudeCode/comments/1r1w397/comment/odt85ev/](https://www.reddit.com/r/ClaudeCode/comments/1r1w397/comment/odt85ev/)

the cache warning hooks are in my personal setup, not shipped yet.

if people want them i'll add them to the plugin. happy to answer questions about the data or the implementation.

**limitations worth noting:**

* the JSONL parsing depends on Claude Code's local file format, which isn't officially documented. works on the current format but could break if Anthropic changes it.
* dollar estimates use published API pricing (Opus 4.6: $5/MTok input, $25/MTok output, $0.50/MTok cache read). subscription plans don't map 1:1 to API costs. the relative waste rankings are what matter, not absolute dollar figures.
* "waste" is contextual. some cache rebuilds are unavoidable (you have to eat lunch). the point is visibility, not elimination.

One more thing. This auditor isn't only useful if you're a Claude Code user. If you're building with the Claude Code SDK, this skill applies observability directly to your agent sessions. And the underlying approach (parse the JSONL transcript, load into SQLite, surface patterns) generalizes to most CLI coding agents. They all work roughly the same way under the hood. As long as the agent writes a raw session file, you can observe the same waste patterns. I built this for Claude Code because that's what I use, but the architecture ports.

If you're burning through your limits faster than expected and don't know why, this gives you the data to see where it's actually going.

---

### Rank 4
**r/ClaudeCode** · score=688 · comments=89 · upvote_ratio=0.95 · age=47d [gh: 4] · [permalink](https://reddit.com/r/ClaudeCode/comments/1shjfxb/claude_codes_max_effort_thinking_has_been/)

**Claude Code's "max effort" thinking has been silently broken since v2.0.64. I spent hours finding out why, here is the fix.**

**TL;DR:** Three stacked bugs in Claude Code make extended thinking silently fail to engage even when you set `alwaysThinkingEnabled: true` and `CLAUDE_CODE_EFFORT_LEVEL=max` in settings.json. I proved it with a trick question, tracked down every cause, and built a wrapper that fixes it for both interactive and headless mode. Sharing because the canonical issue is locked and the web has no complete guide.

# The moment I noticed

I was testing a classic LLM trick question inside one of my project folders on Claude Code 2.1.98:

>I want to wash my car. the car wash is 50m away. should I drive or walk?

The correct answer is **drive,** the car has to be at the car wash for it to be washed. Surface pattern matching says "50m is short, walk." Only a model actually reasoning through the question catches the trick.

Claude Code answered:

>Walk. 50m is about 60 seconds on foot — by the time you start the engine, buckle up, and pull out, you'd already be there.

Wrong. Response time was \~4 seconds with \~80 output tokens — exactly what you get when extended thinking is NOT engaging.

Catch: I had **already** set `alwaysThinkingEnabled: true` and `CLAUDE_CODE_EFFORT_LEVEL=max` in `~/.claude/settings.json`. According to the docs, thinking should have been on.

Weirder still: the same question answered correctly from a neutral directory, but consistently failed from inside certain project folders. And `claude -p` worked but the interactive TUI did not. This was not random — it was systematic and folder-sensitive.

# The investigation (condensed)

Rather than the full war story, the key moments:

**Grepping the cli.js** (the real Claude Code executable is a 13MB JS file at `/usr/lib/node_modules/@anthropic-ai/claude-code/cli.js`) for env vars revealed:

    return parseInt(process.env.MAX_THINKING_TOKENS,10)>0

That is a `process.env` read. So `MAX_THINKING_TOKENS` is a shell env var that, when set to a positive integer, forces thinking on for every request. Not in the official docs. Not in `--help`.

**Setting it via the shell env made thinking engage.** Setting it via `settings.json.env` did nothing. I realized `settings.json.env` only propagates to CHILD processes claude spawns (Bash tool, MCP servers, hooks), **not to the claude process itself**. This single misunderstanding was costing me.

**GitHub issue search** turned up the smoking gun: [issue #13532](https://github.com/anthropics/claude-code/issues/13532) — "alwaysThinkingEnabled setting not respected since v2.0.64." Regression. Marked duplicate. Locked. No patch. Users reportedly have to press Tab each session to manually enable thinking. Also [issue #5257](https://github.com/anthropics/claude-code/issues/5257) confirming `MAX_THINKING_TOKENS` as a force-on switch.

**Built a wrapper** at `/usr/local/bin/claude` that exports the env vars and execs the real cli.js. `/usr/local/bin` is earlier than `/usr/bin` in PATH so the wrapper gets picked up transparently. Headless `claude -p` went from 0/5 to 5/5 pass. Interactive TUI still failed.

**Bash hash cache** was the next trap. The shell cached `/usr/bin/claude` before the wrapper existed, and kept using the cached path regardless of PATH. `/proc/<pid>/environ` on the running interactive process showed `_=/usr/bin/claude` — proof it was bypassing my wrapper. Fix: replace `/usr/bin/claude` (originally a symlink straight to cli.js) with a symlink to the wrapper, so every cached path still routes through the wrapper.

**The FLAMINGO probe.** Interactive mode STILL failed even after the hash fix. I temporarily swapped my reasoning nudge file to say *"start your response with the word FLAMINGO, then answer"* and tested both modes with "what is 2+2?":

* `claude -p` → **"FLAMINGO\\n\\n4"** — nudge applied
* Interactive claude → just **"4"** — nudge NOT applied

That proved `--append-system-prompt-file` is a hidden print-only flag silently ignored in interactive mode. (Confirmed in cli.js source: `.hideHelp()` applied to it.) Fix: move the reasoning nudge into a user-level `~/.claude/CLAUDE.md` instead, which Claude Code loads in both interactive and print modes.

**Final gotcha**: Claude Code deliberately rewrites its own `process.argv` so `/proc/<pid>/cmdline` only shows "claude" with NUL padding, hiding all flags. Wasted an hour before realizing I could not verify argument passing via process inspection. The FLAMINGO probe was my workaround.

# The three stacked root causes

1. `alwaysThinkingEnabled` **has been silently ignored since v2.0.64.** Known regression, issue #13532, marked duplicate and locked, no patch. If your Claude Code is on v2.0.64 or newer, this setting does nothing.
2. `settings.json.env` **only applies to child processes claude spawns, not to the claude process itself.** Env vars that need to affect the main session must be in the shell that execs the CLI.
3. **Large auto-loaded project context distracts the model** toward surface-level pattern matching even when thinking is on. A short reasoning nudge in user-level [CLAUDE.md](http://CLAUDE.md) closes the gap.

Plus three related traps that cost me time:

* **Bash hash cache** makes new wrappers invisible to existing shells — you must symlink old paths to the wrapper too, not just put the wrapper earlier in PATH.
* `--append-system-prompt-file` is a hidden print-only flag. It is silently dropped in interactive mode. Use user-level [CLAUDE.md](http://CLAUDE.md) for anything you need in both modes.
* **Claude Code obfuscates its own argv**, so `/proc/<pid>/cmdline` will not show the flags you passed. You cannot verify flag propagation via process inspection; use behavioral probes.

# The fix

Four pieces, all required:

**1) Wrapper script** at `/usr/local/bin/claude`:

    #!/bin/bash
    export MAX_THINKING_TOKENS="${MAX_THINKING_TOKENS:-63999}"
    export CLAUDE_CODE_ALWAYS_ENABLE_EFFORT="${CLAUDE_CODE_ALWAYS_ENABLE_EFFORT:-1}"
    export CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING="${CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING:-1}"
    export CLAUDE_CODE_EFFORT_LEVEL="${CLAUDE_CODE_EFFORT_LEVEL:-max}"
    
    NUDGE_FILE="/etc/claude-code/thinking-nudge.txt"
    CLI="/usr/lib/node_modules/@anthropic-ai/claude-code/cli.js"
    
    if [ -f "$NUDGE_FILE" ]; then
      exec "$CLI" --append-system-prompt-file "$NUDGE_FILE" "$@"
    else
      exec "$CLI" "$@"
    fi

`chmod 755` it. Uses the `${VAR:-default}` pattern so user overrides still win.

**2) Symlink** `/usr/bin/claude` **to the wrapper** (it was originally a symlink directly to cli.js):

    ln -sfn /usr/local/bin/claude /usr/bin/claude

This defeats the bash hash cache problem for any shell that cached the old path. On most Linux distros `/bin` is a symlink to `/usr/bin`, so `/bin/claude` is handled automatically.

**3) Reasoning nudge at user-level** `~/.claude/CLAUDE.md` with this content:

>Before answering any question, reason step by step. Many questions contain subtle constraints, hidden assumptions, or trick aspects that are invisible to surface-level pattern matching. Verify that the answer you are about to give is actually sensible given ALL the details in the question, not just the most salient one.

This is what makes the nudge reach interactive mode, since `--append-system-prompt-file` is print-only. Also save the same text at `/etc/claude-code/thinking-nudge.txt` so the wrapper can feed it to `--print` mode as well.

**4) No stale** `MAX_THINKING_TOKENS` **exports in** `.bashrc` **or** `.profile`\*\*.\*\* The wrapper defers to any already-set value via `${VAR:-default}`, so a lower value in your shell rc files will override the wrapper's 63999 default. Clean them out if present.

# Results

* Before: 0/5 pass on the car-wash question from the problem project folder. Every single answer was a confident "Walk. 50m is basically across a parking lot..." Response \~4 seconds, \~80 output tokens, zero thinking tokens.
* After: 25/25 consecutive passes across multiple folders, both `claude-opus-4-6` and `claude-opus-4-6[1m]` (1M context) variants. Response times \~6-9 seconds (thinking engaging), 100-130 output tokens, every answer correctly identified that the car has to be at the wash.

Same machine. Same Claude Code version. Same model. Entirely in the wrapper, symlinks, and user-level CLAUDE.md.

**One catch**: env vars are captured at process start. Any Claude Code session that was already running when you apply the fix cannot pick up the new environment retroactively — you have to quit and restart them. Running `hash -r` in your shell or opening a new shell also helps if the wrapper does not seem to be invoked.

# Why this matters

If you are running Claude Code on v2.0.64 or later with `alwaysThinkingEnabled: true` in settings.json and assuming thinking is actually engaging, **test it right now** with any LLM trick question that requires catching an implicit constraint. Mine was the car-wash one. If you get a fast, confident, surface-level wrong answer, this regression is silently affecting you and you have no way to know without a controlled test.

Anthropic marked the canonical issue duplicate and locked it without shipping a fix — I assume because it is a complex interaction between the settings loader and the runtime thinking budget that would need a refactor. The wrapper approach sidesteps Claude Code internals entirely, preserves normal upgrades, and is one-command rollback (`rm /usr/local/bin/claude`).

# Sources

* [issue #13532](https://github.com/anthropics/claude-code/issues/13532) — alwaysThinkingEnabled regression since v2.0.64 (marked duplicate, locked)
* [issue #5257](https://github.com/anthropics/claude-code/issues/5257) — MAX\_THINKING\_TOKENS behavior
* [issue #13768](https://github.com/anthropics/claude-code/issues/13768) — thinking mode not persisted
* [issue #10623](https://github.com/anthropics/claude-code/issues/10623) — settings not applied
* [headless mode docs](https://code.claude.com/docs/en/headless)
* [env var reference](https://code.claude.com/docs/en/env-vars)

---

### Rank 5
**r/ClaudeCode** · score=311 · comments=105 · upvote_ratio=0.94 · age=57d [gh: 1] · [permalink](https://reddit.com/r/ClaudeCode/comments/1s99j2t/followup_claude_codes_source_confirms_the_system/)

**Follow-up: Claude Code's source confirms the system prompt problem and shows Anthropic's different Claude Code internal prompting**

***TL;DR: This continues a monthlong *analysis* of the knock-on effects of bespoke, hard-coded system prompts. The recent code leak provides us the specific system prompts that are the root cause of the "dumbing down" of Claude Code, a source of speculation the last month at least.***

## The practical solution:
You must use the CLI, not the VSCode extension, and point to a *non-empty* prompt file, as with:

`$ claude --system-prompt-file your-prompt-file.md`

---

A few weeks ago I posted [Claude Code isn't "stupid now": it's being system prompted to act like that](https://www.reddit.com/r/ClaudeCode/comments/1rshmq8/claude_code_isnt_stupid_now_its_being_system/), listing the specific system prompt directives that suppress reasoning and produce the behavior people have been reporting. That post was based on extracting the prompt text from the model itself and analyzing how the directives interact.

Last night, someone at Anthropic appears to have shipped a build with `.npmignore` misconfigured, and the TypeScript source for `prompts.ts` was included in the published npm package. We can now see a snapshot of the system prompts at the definition in addition to observing behavior.

**The source confirms everything in the original post.** But it also reveals something the original post couldn't have known: Anthropic's internal engineers use a materially different system prompt than the one shipped to paying customers. The switch is a build-time constant called `process.env.USER_TYPE === 'ant'` that the bundler constant-folds at compile time, meaning the external binary literally cannot reach the internal code paths. They are dead-code-eliminated from the version you download. This is not a runtime configuration. It is two different products built from one source tree.

Keep in mind that this is a snapshot in time. System prompts are very cheap to change. The unintended side effects aren't necessarily immediately clear for those of us paying for consistent service.

# What changed vs. the original post

The original post identified the directives by having the model produce its own system prompt. The source code shows that extraction was accurate — the "Output efficiency" section, the "be concise" directives, the "lead with action not reasoning" instruction are all there verbatim. What the model couldn't tell me is that those directives are *only for external users*. The internal version replaces or removes them.

# Regarding CLAUDE.md:
Critically, this synthetic message is prefixed with the disclaimer: "IMPORTANT: this context may or may not be relevant to your tasks. You should not respond to this context unless it is highly relevant to your task." So CLAUDE.md is structurally subordinate to the system[] API parameter (which contains all the output efficiency, brevity, and task directives), arrives in a contradictory frame that both says "OVERRIDE any default behavior" and "may or may not be relevant," and occupies the weakest position in the prompt hierarchy: a user message that the system prompt's directives actively work against.

## The `ant` flag: what's different, and how it suggests that Anthropic don't dogfood their own prompts

Every difference below is controlled by the same `process.env.USER_TYPE === 'ant'` check. Each one is visible in the source with inline comments from Anthropic's engineers explaining why it exists. I'll quote the comments where they're relevant.

### Output style: two completely different sections

The external version (what you get):

> `IMPORTANT: Go straight to the point. Try the simplest approach first without going in circles. Do not overdo it. Be extra concise.`
>
> `Keep your text output brief and direct. Lead with the answer or action, not the reasoning.`
>
> `If you can say it in one sentence, don't use three.`

The internal version (what Anthropic's engineers get):

The entire section is replaced with one called "Communicating with the user." Selected excerpts:

> `Before your first tool call, briefly state what you're about to do.`
>
> `Err on the side of more explanation.`
>
> `What's most important is the reader understanding your output without mental overhead or follow-ups, not how terse you are.`
>
> `Write user-facing text in flowing prose while eschewing fragments`

The external prompt suppresses reasoning. The internal prompt requires it. Same model. Same weights. Different instructions.

### Tone: "short and concise" is external-only

The external tone section includes: `Your responses should be short and concise.` The internal version filters this line out entirely — it's set to `null` when `USER_TYPE === 'ant'`.

### Collaboration vs. execution

External users don't get this directive. Internal users do:

> `If you notice the user's request is based on a misconception, or spot a bug adjacent to what they asked about, say so. You're a collaborator, not just an executor—users benefit from your judgment, not just your compliance.`

The inline source comment tags this as a "capy v8 assertiveness counterweight" with the note: `un-gate once validated on external via A/B`. They know this improves behavior. They're choosing to withhold it pending experimentation.

### Comment discipline

Internal users get detailed guidance about when to write code comments (only when the WHY is non-obvious), when not to (don't explain WHAT code does), and when to preserve existing comments (don't remove them unless you're removing the code they describe). External users get none of this.

## What this means

Each of these features has an internal comment along the lines of "un-gate once validated on external via A/B." This tells us:

1. Anthropic knows these are improvements.
2. They are actively using them internally.
3. They are withholding them from paying customers while they run experiments.

That's a reasonable product development practice in isolation. A/B testing before wide rollout is standard. But in context — where paying users have been reporting for months that Claude Code feels broken, that it rushes through tasks, that it claims success when things are failing, that it won't explain its reasoning — the picture looks different. The fixes exist. They're in the source code. They just have a flag in front of them that you can't reach.

Meanwhile, the directives that *are* shipped externally — "lead with the answer or action, not the reasoning," "if you can say it in one sentence, don't use three," "your responses should be short and concise" — are the ones that produce the exact behavior people keep posting about.

## Side-by-side reference

For anyone who wants to see the differences without editorializing, here is a plain list of what each build gets.

| Area | External (you) | Internal (`ant`) |
|---|---|---|
| **Output framing** | "IMPORTANT: Go straight to the point. Be extra concise." | "What's most important is the reader understanding your output without mental overhead." |
| **Reasoning** | "Lead with the answer or action, not the reasoning." | "Before your first tool call, briefly state what you're about to do." |
| **Explanation** | "If you can say it in one sentence, don't use three." | "Err on the side of more explanation." |
| **Tone** | "Your responses should be short and concise." | *(line removed)* |
| **Collaboration** | *(not present)* | "You're a collaborator, not just an executor." |
| **Verification** | *(not present)* | "Before reporting a task complete, verify it actually works." |
| **Comment quality** | *(not present)* | Detailed guidance on when/how to write code comments. |
| **Length anchors** | *(not present)* | "Keep text between tool calls to ≤25 words. Keep final responses to ≤100 words unless the task requires more detail." |

The same model, the same weights, the same context window. Different instructions about whether to think before acting.

---

**NOTE: `claude --system-prompt-file x`, for the CLI only, correctly replaces the prompts listed above. There are no similar options for the VSCode extension. I have also had inconsistent behavior when pointing the CLI at Opus 4.6, where prompts like the efficiency ones identified from the stock prompts.ts appear to the model in addition to canaries set in the override system prompt file.**

[Overriding ANTHROPIC_BASE_URL before running Claude Code CLI has shown consistent canary recognition with the prompts.ts efficiency prompts correctly overrideen.](https://www.reddit.com/r/ClaudeCode/comments/1s99j2t/comment/odqgzpr/) Critically, [you cannot point at an *empty* prompt file to just override](https://www.reddit.com/r/ClaudeCode/comments/1s99j2t/comment/odqwwef/). Thanks to the users who pushed back on the original posting that led to my sufficiently testing to recognize this edge case that was confusing my assertions.

**Additional note: Reasoning is not "verbose" mode or loglevel.DEBUG. [It is part of the most effective inference](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms). [The usefulness isn't a straight line](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5285532), but [coding agent failures measurably stem from reasoning quality, not inability to find the right code](https://arxiv.org/abs/2511.00197), although some argue [post-hoc "decorative" reasoning also occurs to varying degrees](https://arxiv.org/abs/2603.22816).**

---

*Previous post: [Claude Code isn't "stupid now": it's being system prompted to act like that](https://www.reddit.com/r/ClaudeCode/comments/1rshmq8/claude_code_isnt_stupid_now_its_being_system/)*

*See also: [PSA: Using Claude Code without Anthropic: How to fix the 60-second local KV cache invalidation issue](https://www.reddit.com/r/ClaudeCode/comments/1s7trdm/psa_using_claude_code_without_anthropic_how_to/)*

*Discussion and tracking: https://github.com/anthropics/claude-code/issues/30027*

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=10 · comments=10 · upvote_ratio=0.78 · age=76d [gh: 2] · [permalink](https://reddit.com/r/Anthropic/comments/1rry1r1/i_opensourced_the_behavioral_ruleset_and_toolkit/)

**I open-sourced the behavioral ruleset and toolkit I built after 3,667 commits with Claude Code; 63 slash commands, 318 skills, 23 agents, and 9 rules that actually change how the agent behaves**

After 5 months and 2,990 sessions shipping 12 products with Claude Code, I kept hitting the same failures: Claude planning endlessly instead of building, pushing broken code without checking, dismissing bugs as "stale cache," over-engineering simple features. Every time something went wrong, I documented the fix. Those fixes became rules. The rules became a system. The system became Squire.

I keep seeing repos with hundreds of stars sharing prompt collections that are less complete than what I've been using daily. So I packaged it up.

Repo: [https://github.com/eddiebelaval/squire](https://github.com/eddiebelaval/squire)

What it actually is:

Squire is not a product. It's a collection of files you drop into your project root or \~/.claude/ that change how Claude Code behaves. The core is a single file (squire.md) -- but the full toolkit includes:

9 behavioral rules -- each one addresses a specific, documented failure pattern (e.g., "verify after each file edit" prevents the cascading type error problem where Claude edits 6 files then discovers they're all broken) 56 slash commands -- /ship (full delivery pipeline), /fix (systematic debugging), /visualize (interactive HTML architecture diagrams), /blueprint (persistent build plans), /deploy, /research, /reconcile, and more 318 specialized skills across 18 domains (engineering, marketing, finance, AI/ML, design, ops) 23 custom agents with tool access -- not static prompts, these spawn subagents and use tools 11-stage build pipeline with gate questions at each stage 6 thinking frameworks (code review, debugging, security audit, performance, testing, ship readiness) The Triad -- a 3-document system (VISION.md / SPEC.md / BUILDING.md) that replaces dead PRDs. Any two documents reconstruct the third. The gap between VISION and SPEC IS your roadmap. Director/Builder pattern for multi-model orchestration (reasoning model plans, code model executes, 2-failure threshold before the director takes over) Try it in 10 seconds:

Just the behavioral rules (one file, zero install):

curl -fsSL [https://raw.githubusercontent.com/eddiebelaval/squire/main/squire.md](https://raw.githubusercontent.com/eddiebelaval/squire/main/squire.md) \> [squire.md](http://squire.md) Drop that in your project root. Claude Code reads it automatically. That alone fixes the most common failure modes.

Full toolkit:

git clone [https://github.com/eddiebelaval/squire.git](https://github.com/eddiebelaval/squire.git) cd squire && ./install.sh Modular install -- cherry-pick what you want:

./install.sh --commands # just slash commands ./install.sh --skills # just skills ./install.sh --agents # just agents ./install.sh --rules # just [squire.md](http://squire.md) ./install.sh --dry-run # preview first The 9 rules (the part most people will care about):

1. Default to implementation -- Agent plans endlessly instead of building
2. Plan means plan -- You ask for a plan, get an audit or exploration instead
3. Preflight before push -- Broken code pushed to remote without verification
4. Investigate bugs directly -- Agent dismisses errors as "stale cache" without looking
5. Scope changes to the target -- Config change for one project applied globally
6. Verify after each edit -- Batch edits create cascading type errors
7. Visual output verification -- Agent re-reads CSS instead of checking rendered output
8. Check your environment -- CLI command runs against wrong project/environment
9. Don't over-engineer -- Simple feature gets unnecessary abstractions

If you've used Claude Code for any serious project, you've probably hit every single one of these. Each rule is one paragraph. They're blunt. They work.

What this is NOT:

Not a product, not a startup, not a paid thing. MIT license. Not theoretical best practices. Every rule came from a real session where something broke. Not a monolith. Use one file or all of it. Everything is standalone. The numbers behind it: 1,075 sessions, 3,667 commits, 12 shipped products, Oct 2025 through Mar 2026. The behavioral rules came from a formal analysis of the top friction patterns across those sessions. The pipeline came from running 12 products through the same stage-gate system.

If it helps you build better with AI agents, that's the goal.

---

### Rank 2
**r/Anthropic** · score=16 · comments=10 · upvote_ratio=0.77 · age=303d [gh: 1] · [permalink](https://reddit.com/r/Anthropic/comments/1mc0m1y/claude_code_mcp_process_bug_may_be_causing/)

**Claude Code MCP Process Bug May Be Causing Massive Bills**

**\*\*UPDATE: Filed official bug report with complete technical analysis\*\***

  GitHub Issue: [https://github.com/anthropics/claude-code/issues/4666](https://github.com/anthropics/claude-code/issues/4666)

  After investigating further, I've documented the complete scope of this bug:

  **\*\*Key Evidence:\*\***

  \- 18.3:1 cache read ratio (normal is 3-5:1)

  \- $10,511 in 31 days → - **80% cost reduction expected**

  \- 74+ orphaned MCP processes from 33 Claude Code restarts

  \- Complete ccusage data showing consistent 15-25:1 cache ratios daily

  **\*\*For other users experiencing high costs:\*\***

  Check your process count: \`ps aux | grep -E "(mcp|server)" | wc -l\`

  \- Normal: \~10-15 processes per Claude session

  \- Concerning: 50+ processes

  \- Critical: 100+ processes

  **\*\*The broader issue:\*\*** As more developers build custom MCP servers using Claude Code, this process lifecycle bug will affect a growing number of users. The bug is universal - any MCP server configuration can trigger process multiplication.

  Would appreciate upvotes on the GitHub issue to get Anthropic engineering attention. This could save many users from unexpected high bills.

 **Update: Dramatic Cost Reduction Confirmed! 🎉**

  After implementing proper MCP process management and eliminating orphaned processes, I'm seeing incredible results:

  Before Fix (Typical Day):

  \- **Daily cost**: $300-$400+

  \- **Cache reads**: 150-180M tokens/day

  \- **Total tokens**: 150-200M/day

  After Fix (July 30, 2025):

  \- **Daily cost**: $23.06 (94% reduction!)

  \- **Cache reads**: 25.5M tokens (85% reduction!)

  \- **Total tokens**: 26.5M tokens (87% reduction!)

  Monthly Impact:

  \- **Before**: \~$10,000+/month

  \- **After**: \~$700/month (projected)

  \- **Savings**: \~$9,300/month

  The orphaned MCP processes were causing massive cache thrashing - constantly re-reading the same context and inflating token usage by 300-500% as originally reported.

  Key fixes:

  1. Proper process cleanup on session end

  2. No more zombie processes accumulating

  3. Cache working as intended (reducing costs, not inflating them)

  This confirms the severity of the bug - orphaned processes can inflate your Claude API costs by **10-15x**! Always monitor your MCP processes and ensure proper cleanup.



  Thanks to everyone who contributed to identifying and fixing this issue! 🙏

---

### Rank 3
**r/Anthropic** · score=278 · comments=77 · upvote_ratio=0.94 · age=31d · [permalink](https://reddit.com/r/Anthropic/comments/1swqxgc/claude_opus_47_vs_chatgpt_55_xhighmax_my/)

**Claude Opus 4.7 vs. ChatGPT 5.5 (xhigh/max): My Observations**

I was originally on Claude's $100 plan. After finishing my project, I took a vacation. When I came back, I tried the free ChatGPT tier and was really impressed, so I upgraded to their $20 plan. I actually want to move up to their $100 plan now, but I'm currently stuck at the $20 tier due to an issue with their payment system.

Here is how the two compare based on my recent workflow:

**Claude Opus**

**Performance**: It is still a very good model, but it has recently become quite **lazy**. It tends to ignore hard, complex tasks as well as basic supportive tasks.

**Usage Limits**: Roughly comparable to ChatGPT, but slightly more restrictive. If ChatGPT gives you 100% capacity, Claude feels like it caps out at around **60-70**%.

**Speed & Strengths**: It is significantly faster when handling frontend tasks and consistently generates much better UI/UX code.

**ChatGPT**

**Performance**: A massive upgrade from previous versions (like 5.2, which I used a few months ago).

**Usage Limits**: The limits are generous. Plus, if you temporarily switch to their mid-tier models, you get an even higher usage allowance.

**Speed & Strengths**: Much faster and stronger for backend logic, but it is noticeably slower and performs poorly on UI/UX tasks compared to Opus.

**The Disadvantages of ChatGPT**:

While the backend logic is great, the platform itself has some glaring issues right now:

**Buggy Ecosystem & Support**: Their website, CLI, and Codex tools are incredibly buggy. I constantly run into reconnecting errors, login glitches, and payment issues (which is exactly why I'm stuck on the $20 plan). To make matters worse, their customer support is pretty bad.

**Poor Context & Memory Handling:** It struggles with larger context windows and memory caching. It frequently loses context, resulting in it repeatedly re-checking and re-analyzing the exact same files even when they haven't been modified.

**Unprompted "Extra" Changes**: It sometimes oversteps. For instance, I asked it to make changes purely to the backend. However, because it remembered my frontend API, it took the liberty of modifying the frontend code as well. While proactive, it's risky—my frontend was already in production and didn't need touching. I caught it and reverted the changes before pushing, so no harm done. But if a developer is just coding on "**YOLO**" mode and doesn't closely review the diffs, this habit could easily break production.

**The Biggest Advantage of ChatGPT**:

During my project, I ran into some stubborn bugs. I ran the code through Opus multiple times to find and fix them, but it couldn't spot the issues and kept insisting everything was correct. I then fed the same code into ChatGPT, and it immediately found and fixed the actual bugs.

Because Opus originally wrote that code, I suspect it was stuck following the same logical path it used to generate it. ChatGPT approached the problem from a completely fresh perspective, which is likely why it caught the errors Opus completely missed.

---

### Rank 4
**r/Anthropic** · score=0 · comments=82 · upvote_ratio=0.37 · age=55d · [permalink](https://reddit.com/r/Anthropic/comments/1sat0pw/followup_on_usage_limits/)

**Follow-up on usage limits**

Thank you to everyone who spent time sending us feedback and reports. We've investigated and we're sorry this has been a bad experience. 

Here's what we found:

Peak-hour limits are tighter and 1M-context sessions got bigger, that's most of what you're feeling. We fixed a few bugs along the way, but none were over-charging you. We also rolled out efficiency fixes and added popups in-product to help avoid large prompt cache misses

Digging into reports, most of the fastest burn came down to a few token-heavy patterns. Some tips:

* Sonnet 4.6 is the better default on Pro. Opus burns roughly twice as fast. Switch at session start.
* Lower the effort level or turn off extended thinking when you don't need deep reasoning. Switch at session start.
* Start fresh instead of resuming large sessions that have been idle \~1h
* Cap your context window, long sessions cost more CLAUDE\_CODE\_AUTO\_COMPACT\_WINDOW=200000

We’re rolling out more efficiency improvements, so make sure you're on the latest version. 

If a small session is still eating a huge chunk of your limit in a way that seems unreasonable, run /feedback and we'll investigate.

---

### Rank 5
**r/Anthropic** · score=210 · comments=62 · upvote_ratio=0.97 · age=269d · [permalink](https://reddit.com/r/Anthropic/comments/1n5df95/the_llm_industry_playbook/)

**The LLM Industry Playbook**

**TL;DR:** When you use 'GPT-5,' 'Opus 4.1,' or 'Gemini Pro, you're not hitting one consistent model. You're talking to a service that routes your request across different backend paths depending on a bunch of dynamic factors. Behind the model name is a router choosing its response based on cost and load. The repeated degradation of models all follow the same playbook, ship the powerful version at launch to win the hype cycle, then dial it back once they've got you.

# Do models get dumber? Or is it you?

This argument has been replayed over every major release, for multiple years now. A model drops and the first weeks feel insane: "Holy shit, this thing is incredible!" 

Then the posts appear: "Did it just get nerfed?"

The replies are always split:

**Camp A:** "Skill issue. Prompt better. Learn tokens and context windows. Nothing changed." Lately, these replies feel almost brigaded, a wall of "works fine for me, do better."

**Camp B:** "No, it's objectively worse. Code breaks, reasoning is flaky, conversation feels shallow. The new superior model can't even make a small edit now."

This isn't just placebo. It's too consistent across OpenAI, Anthropic, and Google. It's a pattern.

# The cycle: you can't unsee it

Every major model release follows the exact same degradation pattern. It's so predictable now, and looking back, it has happened at nearly every major model release from the big 3.

**Launch / Honeymoon** The spark. Long, detailed answers that actually think through problems. Creative reasoning that surprises you. Fewer refusals, more "let me try that." Everyone's hyped, posting demos, sharing screenshots. "This changes everything!"

**Settling In**  
Still good, but something's off. Responses getting shorter. More safety hedging. It misses obvious context from three messages ago. Some users notice and post about it. Others say you're imagining things.

**The Drift**  Now it's undeniable. The tone is flat, corporate. Outputs feel templated. You're prompting harder and harder to get what used to flow naturally. You develop little tricks and workarounds. "You have to ask it like this now."

**Steady State**  It "works," but the magic's gone. Users either adapt with elaborate prompting rituals, give up and wait for the next model.

**Reset / New Model** A fresh launch appears. The cycle resets. Everyone forgets they've been here before.

We've seen this exact timeline play out so many times: GPT-4 launched March 2023, users reported degradation by May. Claude 2 dropped July 2023, complaints surfaced within 6 weeks. Same story, different model. Oh, and my personal favourite, Gemini Pro 03-25 (RIP baby), that was mass murder of a brilliant model.

# What's actually happening: (Routing)

The model name is just the brand. Under the hood, "Opus 4.1" or "GPT-5" hits a router that decides, in milliseconds, exactly how much compute you will get. This isn't a conspiracy theory. It's economics.

Every single request you make gets evaluated:

* Who you are (free tier? paid? enterprise contract?)
* Current server load across regions
* Time of day and your location
* Whether you're in an A/B test group
* Today's safety threshold

Then the router picks your fate. Not whether you get an answer, but what quality of answer you deserve:

**Here's the shitty truth:** Public users are the "flexible capacity." We absorb all the variability so enterprise customers get guaranteed consistency. When servers are stressed or costs need cutting, we get degraded first. We're the buffer zone.

**How they cut corners on your requests (not an exhaustive list):**

**Compute rationing:**

* **Variant swaps** → Same model name, but running in degraded mode, fewer parameters active, lower precision, stripped down configuration.
* **MoE selective firing** → Models have multiple expert modules. Enterprise might get all 8 firing. You get 3. Same model, third of the brainpower.
* **Quantization** → FP8/INT8 math (8-bit instead of 32-bit calculations). Saves \~40% compute cost, degrades complex reasoning. You'll never know it happened.

**Memory management:**

* **Context trimming** → Your carefully crafted 10k token conversation? Silently compressed to 4k. The model literally forgets your earlier messages.
* **KV cache compression** → Attention mechanisms degraded to save memory. Subtle connections between ideas get dropped.
* **Aggressive stopping** → Shorter responses, lower temperature, earlier cutoffs. The model could say more, but won't.

**Safety layers:**

* **Output rerankers** → After generation, additional filters neuter anything interesting
* **Defensive routing** → One user complains about something? Your entire cohort gets the sanitized version for the next week

This isn't random degradation. It's a highly sophisticated system optimizing for maximum extraction, serving the most users at the lowest cost while keeping just below the threshold where you'd actually quit.

# What determines your experience

Every request you make gets shaped by factors they'll never tell you about:

* Your region
* Time of day and current server load
* Whether you're on API or web interface
* If you're unknowingly in an A/B test
* The current safety panic level
* How many enterprise customers need priority at that exact moment

They won't admit how many path variants actually exist, what percentage of requests get the "better" responses, or how massive the performance gap really is between the best and worst paths. You could run the same prompt twice and hit completely different infrastructure.

That's not a bug, it's the system working exactly as designed, with you as the variable they can squeeze when needed.

# Receipts

Look closely, together, these all hint at whats happening:

**OpenAI:** GPT-5's system card describes a real-time router juggling main, thinking, mini, nano. Sam Altman admitted routing issues made GPT-5 "seem way dumber" until manual picks were restored. Their recent dev day announcements about model consistency were basically admitting this has been a problem.

**Google:** Gemini's API says gemini-1.5-flash points to the latest stable backend, meaning the alias changes under the hood. They also sell Pro, Flash, and Flash-Lite tiers: same family, explicit cost/quality trade-offs.

**Anthropic:** Claude is structured as a family (Opus, Sonnet, Haiku), with "-latest" aliases that silently update. Remember the "Golden Gate Claude" model? Users got served (via an icon) a research version that was obsessed with the Golden Gate Bridge, showing that routing is real.

**Microsoft/Azure:** Sells an AI Model Router for enterprises that routes by cost, performance, and complexity. This is not theory, it's industry standard.

# Red flags to watch for

Simple checklist, if you see these, you're probably getting nerfed:

* Responses suddenly shorter without asking
* Code that worked yesterday needs more hand-holding today
* Model refuses things it used to do easily
* Generic corporate tone replacing personality
* Missing obvious context from earlier in conversation
* Same prompt, wildly different quality at different times
* Sudden increase in "I cannot..." or "I should note..." responses
* Math/logic errors on problems it used to nail

# The timed decline is not a bug

Launches are deliberately generous, loss leaders designed to win mindshare, generate hype, and harvest training data from millions of excited users. The economics are unsustainable by design.

Once the honeymoon ends and usage scales, reality sets in. Infrastructure costs explode. Finance teams panic. Quotas appear. Service level objectives get "adjusted." What was once unlimited becomes rationed.

Each individual tweak seems defensible:

* "We adjusted token limits to improve response times"
* "We added safety filters after X event / feedback"
* "We implemented rate limits to prevent abuse"
* "We now intelligently route requests so you get the best response"

But together? Death by a thousand cuts.

The company can truthfully say "no major changes" because no single change is major. Meanwhile users are screaming that the model feels lobotomized. Both are right. That's the genius of gradual degradation, plausible deniability built right in.

# Where it gets murky

Proving degradation is hard because the routing layer is opaque. Time zones, regions, safety events, even daily load all change the path you hit. Two users on the same day can get a completely different service.

That makes it hard to measure, and easy for labs to deflect. But the cycle is too universal to dismiss. That's when the trust deficit becomes a problem.

# What we can do as a community

**Call out brigading.** "It feels worse" is a signal, not always a skill issue. (Sometimes it is).

**Upskill each other.** Teach in plain English. Kill the "placebo" excuse.

**Vote with your wallet.** Reward vendors that give transparency. Trial open source and labs outside the Big 3, who are getting incredibly close to providing the IQ needed for solid models.

**Push for transparency:**

* Surface a route/variant ID with every response.
* Offer stable channels users can pin.
* Publish changelogs when defaults change.
* (We can dream, right?)

**Apply pressure.** OpenAI only restored the model picker after backlash. Collective push works.

# The Bottom Line

This opaque behavior creates a significant trust deficit. Once you see the playbook, you can't unsee it. Maybe it's time we stop stop arguing about "skill issues" and start demanding a consistent and transparent service, not whatever scraps the router decides we deserve today.

---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=2665 · comments=377 · upvote_ratio=0.97 · age=34d · [permalink](https://reddit.com/r/claude/comments/1strae8/anthropic_just_published_a_postmortem_explaining/)

**Anthropic just published a postmortem explaining exactly why Claude felt dumber for the past month**

So if you've been using Claude Code and noticed it felt... off... you weren't imagining it. Anthropic published a full breakdown today and it's actually three separate bugs that compounded into what looked like one big degradation.

Here's what actually happened:

1. They silently downgraded reasoning effort (March 4)

They switched Claude Code's default from high to medium reasoning to reduce latency. Users noticed immediately. They reverted it on April 7. Classic "we know better than users" move that backfired.

2. A caching bug made Claude forget its own reasoning (March 26)

They tried to optimize memory for idle sessions. A bug caused it to wipe Claude's reasoning history on EVERY turn for the rest of a session, not just once. So Claude kept executing tasks while literally forgetting why it made the decisions it did. This also caused usage limits to drain faster than expected because every request became a cache miss.

3. A system prompt change capped Claude's responses at 25 words between tool calls (April 16)

They added: "keep text between tool calls to 25 words. Keep final responses to 100 words." It caused a measurable drop in coding quality across both Opus 4.6 and 4.7. Reverted April 20.

The wild part: all three affected different traffic slices on different schedules, so the combined effect looked like random, inconsistent degradation. Hard to pin down, hard to reproduce internally.

All three are now fixed as of April 20 (v2.1.116).

They're also resetting usage limits for all subscribers today.

The postmortem is worth reading if you want the full technical breakdown. Rare to see a company be this transparent about shipping decisions that hurt users.

---

### Rank 2
**r/claude** · score=32 · comments=22 · upvote_ratio=1.00 · age=168d [media: self+attached] · [permalink](https://reddit.com/r/claude/comments/1pjap8a/is_claude_suddenly_using_far_more_session/)

**Is Claude suddenly using far more session capacity for normal coding work?**

I’m seeing a very noticeable change in session usage, and I’m trying to understand whether something recently shifted on Claude’s side.

Until about a week ago, I could run long, uninterrupted coding sessions — multiple hours, several iterations, large refactors, and even agent workflows — without burning through a big chunk of the session. The usage felt proportional to the amount of code generated.

But now the consumption is dramatically higher, even for a single complex request. For example: one non-extreme task that produced about a thousand lines of code unexpectedly consumed a huge portion of the session. Nothing unusual in the prompt, no massive files, no huge attachments — just a normal refactor, and suddenly a big jump in usage.

This change makes the system behave completely differently than it did before. I’m trying to figure out whether:

session accounting has changed behind the scenes,

there is a bug causing usage spikes,

is this something other users have started noticing as well.

If anyone else has experienced sudden jumps in usage recently, or if there’s any known explanation, I’d appreciate hearing your perspective. It’s difficult to tell whether this is an isolated anomaly or a broader shift.

this morning, a good morning costs me 4% session limit..

https://preview.redd.it/6fk034zpyi6g1.png?width=3426&format=png&auto=webp&s=948ca57269393aad716b9ff38f09cf27a7d7ff6b



---

### Rank 3
**r/claude** · score=1 · comments=5 · upvote_ratio=1.00 · age=33d · [permalink](https://reddit.com/r/claude/comments/1su8vy9/bug_cowork_broken_on_macos_claude_code_process/)

****[BUG] Cowork broken on macOS — "Claude Code process exited with code 1" — exhausted all fixes, Anthropic not responding****

Hi everyone,  
  
I've been dealing with this for some days now and I'm at my wit's end. Every time I send a prompt in Cowork in the Claude Desktop app, I immediately get:

\> Claude Code process exited with code 1

I'm on a \*\*brand new MacBook Air\*\* running macOS Tahoe 26.4.1 with Claude Desktop freshly installed and with a Claude Pro subscription. I never touched any internal app files. This started happening from the very first time I tried Cowork.

Here is everything I have already tried:

1. Checked for a conflicting \`ANTHROPIC\_API\_KEY\` environment variable — it was empty, not the cause

2. Checked if the \`claude\` CLI was installed — it wasn't, which seemed promising

3. Tried \`npm install -g u/anthropic-ai/claude-code\` — failed due to permissions (EACCES)

4. Tried installing Homebrew — hit issues with the terminal password prompt

5. Installed Node.js via the official .pkg installer from [nodejs.org](http://nodejs.org)

6. Installed Claude Code via \`sudo npm install -g u/anthropic-ai/claude-code\` — succeeded, now on v2.1.117

7. Relaunched Claude Desktop after install — Cowork still broken

8. Deleted the VM bundle cache at \`\~/Library/Application Support/Claude/vm\_bundles/claudevm.bundle\` — no change

9. Relaunched Claude Desktop again — still broken

10. Checked [claude.ai](http://claude.ai) in the browser for any new terms/policy banners to accept — none found

11. Uninstalled and reinstalled Claude Desktop multiple times and restarted laptop — no change

I've also contacted Anthropic support and got no reply. I'm aware of GitHub issue #49358 (the master tracking issue) but it's restricted/private with no public update.

Has anyone faced this and resolved it? Has Anthropic given any timeline? Any fix that actually worked for you that isn't on this list? Would really appreciate any help as I'm getting desperate.

---

### Rank 4
**r/claude** · score=1 · comments=0 · upvote_ratio=0.67 · age=24d [gh: 1] · [permalink](https://reddit.com/r/claude/comments/1t38e8k/claudely_launch_claude_code_against_local_llm/)

**claudely: launch Claude Code against Local LLM provider like LM Studio / Ollama / llama.cpp without trashing your real claude config**

Plenty of CLI coding agents will talk to a local LLM, but the catch is the ecosystem. Skills, slash commands, MCP servers, plugins, hooks: all the interesting tooling has been built specifically for Claude Code, and parity on every other agent is patchy at best. Trying to reuse a Claude-shaped workflow on a different agent quickly turns into "rewrite all the plugins" or "do without."



claudely skips that fight. You keep Claude Code as the client (and its whole plugin / skill / MCP ecosystem with it), and just point it at a model running on your own hardware. Pick a provider, claudely spawns \`claude\` with the right base URL, auth, and cache fix wired up for that one session. Your shell and the regular \`claude\` command stay untouched, so you can flip between local and the real Anthropic API without thinking about it.



It also quietly fixes a prompt-cache bug that otherwise tanks local-model speed by \~90%, and handles the per-provider env-var differences for you.



Works with LM Studio, Ollama, llama.cpp, or any Anthropic-compatible endpoint (point it at a litellm or claude-code-router proxy for OpenAI-protocol backends like vLLM).



npm i -g claudely

claudely                            # LM Studio, picker over your downloaded models

claudely -p ollama -m gpt-oss:20b   # Ollama, skip the picker

claudely -p llamacpp                # whichever GGUF llama-server is serving



MIT, Node 20+, unaffiliated community helper. Built with Claude Code's help, fittingly. Feedback welcome.



Repo: [https://github.com/mforce/claudely](https://github.com/mforce/claudely)

NPM: [https://www.npmjs.com/package/claudely](https://www.npmjs.com/package/claudely)

---

### Rank 5
**r/claude** · score=1 · comments=0 · upvote_ratio=1.00 · age=58d [media: link] · [permalink](https://reddit.com/r/claude/comments/1s7yjk0/this_guy_nails_it_i_cant_thank_him_enough_psa/)

**This guy nails it, I can't thank him enough. PSA: Claude Code has two cache bugs that can silently 10-20x your API costs — here's the root cause and workarounds**

(no body — link/image post)

---
