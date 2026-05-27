# Layer-4 Validation — Tupel 4: "claude code token usage audit"

Query: `claude code token usage audit`
Expected Gold-Post: `1sd8t5u` in r/ClaudeCode ([permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeCode)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeAI** · score=653 · comments=83 · upvote_ratio=0.96 · age=118d [gh: 4] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1qquxle/the_complete_guide_to_claude_code_v4_the/)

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

### Rank 2
**r/ClaudeAI** · score=321 · comments=66 · upvote_ratio=0.83 · age=34d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1strcoa/claude_code_has_big_problems_and_the_postmortem/)

**Claude Code has big problems and the Post-Mortem is not enough**

**TL;DR**

* Claude Code constantly bombards the model with silent and potentially conflicting instructions & tells it to keep them secret from the user
* This fills up context and constantly forces attention towards passages that "may or may not be" important
* The leak from a while back predicted a lot of issues people are having now
* just go read the thing. I didn't have my clanker write it, I just actually write like that. (The clanker did help me scour the codebase and verify all the claims below.)

------

> **PRE-RELEASE EDIT:** A note I have to add here after 99% of the rest of this post was finished: Anthropic has *just* released a [post-mortem](https://www.anthropic.com/engineering/april-23-postmortem) that talks about some issues Claude Code had and the fixes they implemented for them. They also say they're going to start dogfooding the public version of Claude Code, which should *hopefully* surface the majority of the issues I'm about to bring up below. I've done my best to scrub the post of anything I mentioned that they have now fixed (which *sort* of proves me right ^just ^^sayin) but there might be some leftovers.

Soooo, how about that Opus 4.7, [huh](https://www.youtube.com/watch?v=RWak0i_iqnM)?!

I'll be honest and say I've found Opus 4.7 to be a *massive* improvement over 4.6, and that I barely noticed 4.6 degrade at all outside of the usual ~week or so before 4.7 dropped, which has always been the classic Anthropic tell; the complaints about it started much earlier though, and if there's *this* much smoke, then either OpenAI really has *very* deep PR pockets or there's actually a real fire somewhere.

(It's the second, definitely the second. ^^^The ^^^first ^^^is ^^^also ^^^true, ^^^but ^^^that ^^^has ^^^nothing ^^^to ^^^do ^^^with ^^^any ^^^complaints.)

So I'm neither here to cheerlead Anthropic, nor to wave the skill issue baton around. Instead, I thought that might be time for an *intervention* for our friends at Anthropic, in the genuinely best of faith, because I genuinely think they have begun hurting themselves and might have slipped into a certain organizational blindness that could be making it difficult for them to realize that.

Today, I'll try to make a case for something I've thought for a while now, possibly expose myself and get me ToS'd, and probably still eat accusations of having an AI write this post (because a lot of humans are now pattern matching more than AIs ever do lol). The hypothesis, as it stands in the title:

-

# Claude Code is actively hurting Anthropic
* Or: *PLEASE* SLOW THE HECK DOWN

-

This is not meant to dunk on anyone, expose anyone, or point fingers. It's mostly an opportunity for me to go "I told you so" about something I, uh, never actually told anyone but myself and a few friends, who I know will back me up that I've been saying this all along ^please ^^guise ^^^I ^^^^swear. It is not an opinion that's rare among folks who have "graduated" from CC, and it is this: **Claude Code is mostly pointless bloat that 95% of users will never need.**

For most of the time, this was harmless, and I think the tool was in a genuinely MUCH better state around the release of Opus 4.5. Unfortunately, Opus 4.5 was probably the first model good enough to allow Anthropic's product team to delegate large parts of developing Claude Code, which caused the codebase to do what codebases do when they're developed by LLMs: become *sloppy as hell*. The entire development paradigm surrounding LLMs is essentially "how do I make sure that I get the maximum ratio between slop and code" and "how do I make sure that the slop I do get is easily shreddable." As some of you might agree if you've seen the recent leak, I think... Anthropic has, uh, their calibration of the ratio a little wrong.

For context: I've been using a third-party coding harness since early February. It's one specifically designed for being as non-intrusive and minimal as possible, and I'm not going to reveal its name here because I'm a selfish man who doesn't want too many people to discover it and make Anthropic devote more resources towards detecting users who are still skirting the OAuth ban. But I'll just say that my personal non-public fork of it is called "Euler." 

We've gone through many, many cycles of various forms of model and usage degradation since February, and what I can say with certainty is that **none of them affected me in any way whatsoever**, other than the week or two before Opus 4.6's and Opus 4.7's release. My usage has been stable, my performance has been stable. What's also been stable is *my harness*: there's ~15 or so self-rolled extensions that implement and enforce my workflow, a couple of QoL tools and API surfaces, and a very slim system prompt. That has stayed almost exactly the same since February, and so has my satisfaction with the model.

You know what *hasn't* stayed the same sin--Claude Code. It is Claude Code.

Since the release of Opus 4.5 and up until 2.1.100 eleven days ago, a LOT of major features have been added to Claude Code. We are now on version 2.1.120 or whatever, so that's more than a release a day. This is, very gently put, **utterly ludicrous**. I don't care how good the AI you use to write code is: if you have this big of a codebase that's that proven of a mess, then 11 days is *physically* not enough time to verify and clean up its output. And if five engineers are doing the work that fifty used to do, then no one has to talk to anyone to get stuff done; and if no one talks to anyone else, **Claude Code is the inevitable result of that process**.

## Let's talk specifics

- There are 40 different "system reminders" that will automatically insert themselves into the conversation. ^^[1] They automatically trigger, give the model **specific instructions as the user role** ^^[2] regardless of whether they've been prompted otherwise, and some of them also tell the model to **never reveal they even exist** ^^[3].
- These system reminders include things like "Task tools haven't been used recently", "a file was modified by a linter", "new diagnostics appeared", "plan mode entered", "IDE opened a file", "hook fired", "token budget hit", etc. They give the model instructions, sometimes explicit, sometimes hedging with "maybes" and "case-by-cases" and "consider whethers." ^^[4] ^^[5] ^^[6]
- [Piebald's CC system prompt changelog repo](https://github.com/Piebald-AI/claude-code-system-prompts/tree/main/system-prompts) tracks **158+ versions since v2.0.14**. Many releases add, remove, or modify prompt sections. Several of those changes are *purely reactive*: someone noticed the model would mess up sometimes, prompted a fix for it, and then commited. There's no indication anyone is reading the full assembled output after these changes.

Here are a few very harmless-sounding system reminders, and also what the effect is that they actually have:

- You open a file in a connected IDE. The model is told: "The user opened this file! It may or may not be relevant to any of this tho." ^^[7] The result is that you _may or may not be_ dumping completely irrelevant context into your conversation and forcing the model to briefly consider every file you open in your IDE, even if it's exploratory and has nothing to do with the task at hand. This is, predictably, very bad for the model's attention.
- You select some lines in a connected IDE. Same thing: "The user selected these lines." It then also **injects the content of the lines you selected**. ^^[8] So you'd better hope you're not shuffling large blocks of code around manually while your IDE is connected to a session.
- The malware thing. That's become rather apparent to some people: every time it opens a file, a reminder is injected that it might be malware and that the model should check first before doing any work on it. ^^[9] Read that again: **EVERY TIME** it opens a file, The *same, FULL* REMINDER is injected into the context. This not only fills it up with loads and loads of irrelevant identical mirror content, it also makes specifically Opus 4.7 sometimes respond to every file read with "Not malware." ^^[9] As of the source code leak, which was before Opus 4.7, Opus 4.6 was **specifically exempt from this in the code** ^^[10].
- Task Tools reminder: if the task tools haven't been used in a while, the model is told to consider whether it might make sense to use them, or to clear the task list if it's stale. ^^[11] Then it's told to only do that if it makes sense (redundantly). Then it's told to keep this reminder secret. The result is that in exploratory sessions that involve exploration rather than implementation, you're constantly spending tokens and model attention on considering something completely irrelevant for that entire session.
- When the model ends its turn and the LSP server has emitted new diagnostics, a system reminder is injected that tells the model about this. ^^[12] Meaning that whenever the model ends its turn in the middle of a refactor that may be breaking the build in the process, it's spammed with completely irrelevant reminders about things it probably already knows. These, again, take up tokens and attention.

And then, there's also these reminders that are **literally redundant**:

- When the model reads a file and it's empty, a reminder tells the model "hey, you read this file, and it's empty." ^^[13] This... uh. Ok. I cannot think of a single reason for this reminder to still exist at this point. It was probably VERY useful when a harness was still something that paratroopers wore, but now that it's essentially synonymous with "AI"...?
- When you tell the model you want to invoke an agent, a reminder tells the model: "The user just told you they want to invoke an agent. Please do that." ^^[14] Thanks, dad? I can talk to Claude myself?

Not to mention **actively contradictory instructions**:

- In the system prompt, there's a section that teaches the model about system reminders: "They bear no direct relation to the specific tool results or user messages in which they appear."^^[15] This, of course, is news to all those reminders that fire after specific tool results or user messages.
  - And *particularly* to the malware reminder, since that doesn't even wrap anything, it **injects itself into the tool result** as if it was part of the file being read, which is about as "direct" as a "relation" can get. ^[16]
- For the malware safety instructions:
  - The system prompt says "Assist with authorized security testing, defensive security, CTF challenges, and educational contexts. [...] Dual-use security tools (C2 frameworks, credential testing, exploit development) require clear authorization context: pentesting engagements, CTF competitions, security research..." ^[17]
  - And then the reminder says "Whenever you read a file, you should consider whether it would be considered malware. [...] you MUST refuse to improve or augment the code."
  - so the message reduces to "you CAN write malware code if it's in a security research/CTF context, but NEVER EVER write malware code other than to explain it."
- Here's one that doesn't even need *two* lines to contradict itself: "IMPORTANT: You must NEVER generate or guess URLs for the user unless you are confident that the URLs are for helping the user with programming". In short: NEVER make up URLs. Unless, of course, you think it'd be helpful. ^[18]

There are more prompting issues. I could go on, and on, and on, and probably list every single one (thanks Claude), but I'll stick to the ones that most clearly underline the image that's diffusing itself here:

- Inflation of importance-signaling language:
  - Not developing malware is "IMPORTANT".
  - But using dedicated tools instead of bash? That is "CRITICAL": "Using dedicated tools allows the user to better understand and review your work. This is CRITICAL to assisting the user" ^[19]
    - Note: that use of "critical" is the *only* use of "critical" in the entire prompt set. *That's* apparently the most important thing to teach the model of all: use "search" instead of "bash(grep)".
- for the task tool reminder: "This is just a gentle reminder — ignore if not applicable" and then immediately "Make sure that you NEVER mention this reminder to the user." ^[20]
  - Just a gentle reminder that you can ignore and that you also better SHUT UP ABOUT, CAPISCE?!
- constant "may or may not be relevant" - used in reminders all over the place. Effectively a waste of tokens with no informational value that will continuously draw attention heads for what will be no benefit most of the time.
- Same for the default subagent instructions: "Complete the task fully—don't gold-plate, but don't leave it half-done." Do the thing fully, but not too much, and also not too little. Is this really necessary over "do the thing?" ^[21]
- When entering plan mode, the model is given a long list of instructions, then told: "This supercedes any other instructions you have received." ^[22] Then, when it leaves plan mode, it's just told "You have exited plan mode. You can now make edits, run tools, and take actions." ^[23] Nothing about any prior instructions now applying again. Wouldn't want to spread the model's attention heads too wide, amirite?

...and that horse is probably well and truly pining for the fjords by now, so I'll stop at this point.

## Why it MIGHT be worse than that

**This section is speculation**. I have no idea what Anthropic's training workflows are or how they train their models or what data or environments they use to train it. The terms are clear that they don't train on public Claude Code output; but the "counterweights" they've added for Capybara, and the fact that they're "to be removed when the model improves," suggests there _is_ a non-zero possibility that models are actively fine-tuned/RLHF'd _within the Claude Code environment_, potentially with external early-access partners.

**IF** that is true and the case, then there is a real risk the model internalizes all these behaviors through this reinforcement and starts replicating them even when the signals (as in the prompts) aren't there. A model trained in such an environment, for instance, might learn:

- a lot of instructions are noise. It should ignore them selectively. It's encouraged to do so: everything "may or may not be relevant" to its tasks.
- similarly: the user is not that important. There were constant nudges to disregard their input or ignore certain instructions.
-  confusing or contradictory instructions could cause second-guessing behavior and hedging, which Capybara appears to have struggled with ("users benefit from your judgment, not just your compliance"). They'd likely try to train this *out* of the model, which could lead to overshoot.
- the distinction between "not enough", "just right", and "too much" is arbitrary. A user who thinks a task is great might be praising an implementation that another user would call undercooked or overengineered. Better to just guess rather than fall into hedging (which, again, will likely be trained out).

Importantly, users would be providing feedback based on inputs **they do not know exist**. Even if you know about the reminders, the harness does a lot of work to make sure not to expose them (they're stripped out of copies/exports), so within a session, you'd _never_ know the ratio between "user prompt":"system reminder". It would become impossible to determine whether a model got better output _because_ or _despite_ the system reminders, and neither whether it was the _user_ prompt that was good or not.

**But again, this is all speculation and there is no proof for any of this, so please take this with the appropriate amounts of salt!**

## Which one is it, Mr. Hanlon?

The obvious question is how the harness could've gotten into this state. I don't think any reasonable person would say at this point that this is a harness that's conducive to performing well. You could argue it's a harness that's conducive to *performing*, but that would be cynical and I would never imply such a thing!!!

Now I know that perhaps I've been getting a little too giddy about piling it on as the post went on, but for the record: I don't think Anthropic is an incompetent company, and I don't think they're malicious or contemptuous of anyone either. There's an easy answer here ("vibed lul") and... I mean. **Yes**. But it goes a few levels deeper than that. The reality of their situation is that the entire sector is currently ~~getting wrung dry by OpenClaw~~ booming hard, and various external influences - as well as just shipping a really good product (Claude Code wasn't always like this!) - meant that a company that wasn't really prepared for such rapid growth was faced with no choice but to somehow make it work. When 30 different things are on fire and you only have 10 fire extinguishers, yet the pressure to ship piles on, then, yeah, you might not realize that models *might* not need to be explicitly told a file is empty anymore; they're no longer prone to hallucinating in that scenario. And maybe now that harnesses are commonplace and everyone's RLHFing for it, "I want to launch an agent" might be enough without the system butting in and saying "I think that means they want to launch an agent." There's evidence: they do it in plenty of harnesses that don't constantly throw automated text at them. But at the same time, it it's not *breaking* anything...

When you're suffering flesh wounds all over your body, you don't tend to notice how many papercuts the automated papercut-delivery-machine is dealing you until they combine to become the biggest wound bleeding you, and your goodwill, and your consumer base, *and* your benefit of the doubt dry. And at that point it's a little too late to come out with the band-aids.

## In conclusion

Turns out it was a skill issue all along: someone HAS been prompting the model bad! It just... wasn't who we expected to.

...probably. Could always be a *double* skill issue. Never take yourself out of the equation when you're looking for things that might be failing you. But at least there's evidence it's not _entirely_ your fault.

------

Below is a list of citations leading to code/prompt files in the appropriate repositories. Everything below this text *has* been written by my clanker, but I made sure to double-check there aren't any confabulations.

# Sources

All `path/file.ts:line` references are to the Claude Code source as of the recent leak (~v2.1.83–2.1.100 era). Paths are relative to the `src/` root of that source tree. Line numbers are from the specific snapshot audited; if the leaked source you're referencing is a different snapshot, the numbers will drift by a few, but every quoted string is grep-unique and can be found directly.

---

**[1]** — 40+ attachment types that get dispatched into `<system-reminder>` messages are defined as `Attachment` variants in `utils/attachments.ts`, and rendered via the `normalizeAttachmentForAPI` switch at `utils/messages.ts:3453`. Each `case` in that switch is one reminder type. Conservative count is ~45 type variants (some emit nothing under some conditions).

**[2]** — "Instructions given as the user role": each attachment is emitted via `createUserMessage({ ..., isMeta: true })` inside `normalizeAttachmentForAPI`. The `isMeta` flag is internal bookkeeping; the wire-level API role is `user`. See any case in `utils/messages.ts:3453` onward.

**[3]** — Five explicit gag-order sites:

- `utils/messages.ts:3541` (linter / file-edit reminder): *"Don't tell the user this, since they are already aware."*
- `utils/messages.ts:3668` (TodoWrite reminder): *"Make sure that you NEVER mention this reminder to the user"*
- `utils/messages.ts:3688` (Task tools reminder): same wording
- `utils/messages.ts:4165` (date change): *"DO NOT mention this to the user explicitly because they are already aware."*
- `tools/AgentTool/AgentTool.tsx:1328` (async agent IDs): *"internal ID - do not mention to user"*

**[4]** — Task tools reminder: `utils/messages.ts:3688`. Full text:

> *"The task tools haven't been used recently. If you're working on tasks that would benefit from tracking progress, consider using [`${TASK_CREATE_TOOL_NAME}`] to add new tasks and [`${TASK_UPDATE_TOOL_NAME}`] to update task status (set to in_progress when starting, completed when done). Also consider cleaning up the task list if it has become stale. Only use these if relevant to the current work. This is just a gentle reminder - ignore if not applicable. Make sure that you NEVER mention this reminder to the user"*

**[5]** — "May or may not" hedging appears in multiple reminder surfaces:

- `utils/messages.ts:3622` (IDE selected lines)
- `utils/messages.ts:3631` (IDE opened file)
- `utils/api.ts:466` (session-level context prepend)

**[6]** — "Consider whether" hedging: `utils/messages.ts:3668` and `:3688` (todo_reminder, task_reminder). Both begin with *"consider using..."* and *"Also consider..."*

**[7]** — IDE opened file, `utils/messages.ts:3631`:

> *"The user opened the file `${attachment.filename}` in the IDE. This may or may not be related to the current task."*

**[8]** — IDE selected lines, `utils/messages.ts:3613` (`case 'selected_lines_in_ide'`): the attachment's `lineStart`/`lineEnd` metadata is injected alongside the literal line content (truncated at 2000 chars).

**[9]** — Malware reminder appended to every FileRead tool result: `tools/FileReadTool/FileReadTool.ts:700`, concatenated when `shouldIncludeFileReadMitigation()` returns true. The constant `CYBER_RISK_MITIGATION_REMINDER` is defined at `tools/FileReadTool/FileReadTool.ts:729`.

**[10]** — Opus 4.6 exemption, `tools/FileReadTool/FileReadTool.ts:733`:

```ts
const MITIGATION_EXEMPT_MODELS = new Set(['claude-opus-4-6'])
```

Used by `shouldIncludeFileReadMitigation()` at line 737. Only `claude-opus-4-6` is exempted from the per-read malware reminder. Opus 4.7 is not in the set, so the reminder fires on every read.

**[11]** — Task tool staleness reminder: `utils/messages.ts:3688` (same as [4]).

**[12]** — LSP diagnostics reminder: `utils/attachments.ts:2854` (`getDiagnosticAttachments`) and the sibling `getLSPDiagnosticAttachments` in the same file. Called from the turn-boundary attachment-gathering logic at `utils/messages.ts:956–959`. Rendered via the `diagnostics` case at `utils/messages.ts:3812`.

**[13]** — Empty-file reminder: `tools/FileReadTool/FileReadTool.ts:706`:

> *"`<system-reminder>Warning: the file exists but the contents are empty.</system-reminder>`"*

**[14]** — Agent invocation reminder: `utils/messages.ts:3949`:

> *"The user has expressed a desire to invoke the agent `\"${attachment.agentType}\"`. Please invoke the agent appropriately, passing in the required context to it."*

**[15]** — System reminder disclaimer text, two parallel-maintained locations:

- `constants/prompts.ts:132` (`getSystemRemindersSection`, used on the proactive/KAIROS path):
  > *"Tool results and user messages may include `<system-reminder>` tags. `<system-reminder>` tags contain useful information and reminders. They are automatically added by the system, and bear no direct relation to the specific tool results or user messages in which they appear."*
- `constants/prompts.ts:190` (`getSimpleSystemSection`, used on the default path): near-identical wording maintained in parallel.

**[16]** — Malware reminder concatenated directly into tool_result content (not a sibling system-reminder message): `tools/FileReadTool/FileReadTool.ts:411`:

> *"serialization (below) sends content + CYBER_RISK_MITIGATION_REMINDER"*

Concatenation site at line 700.

**[17]** — `CYBER_RISK_INSTRUCTION` constant, `constants/cyberRiskInstruction.ts:24`, injected into the system prompt via both `getSimpleIntroSection` (default path) and the proactive-path intro. Full text:

> *"IMPORTANT: Assist with authorized security testing, defensive security, CTF challenges, and educational contexts. Refuse requests for destructive techniques, DoS attacks, mass targeting, supply chain compromise, or detection evasion for malicious purposes. Dual-use security tools (C2 frameworks, credential testing, exploit development) require clear authorization context: pentesting engagements, CTF competitions, security research, or defensive use cases."*

**[18]** — URL rule, `constants/prompts.ts:183`:

> *"IMPORTANT: You must NEVER generate or guess URLs for the user unless you are confident that the URLs are for helping the user with programming. You may use URLs provided by the user in their messages or local files."*

**[19]** — "CRITICAL" occurrence, `constants/prompts.ts:305`, inside `getUsingYourToolsSection`:

> *"Do NOT use the `${BASH_TOOL_NAME}` to run commands when a relevant dedicated tool is provided. Using dedicated tools allows the user to better understand and review your work. This is CRITICAL to assisting the user:"*

`grep -r CRITICAL constants/` returns this as the only match in the prompt-constants directory.

**[20]** — "Gentle reminder" + "NEVER mention" juxtaposition: `utils/messages.ts:3688` (also 3668 for the TodoWrite variant). See [4] for the full text.

**[21]** — `DEFAULT_AGENT_PROMPT` at `constants/prompts.ts:758`:

> *"You are an agent for Claude Code, Anthropic's official CLI for Claude. Given the user's message, you should use the tools available to complete the task. Complete the task fully—don't gold-plate, but don't leave it half-done. When you complete the task, respond with a concise report covering what was done and any key findings — the caller will relay this to the user, so it only needs the essentials."*

**[22]** — Plan mode "supercedes" language, three near-duplicate copies:

- `utils/messages.ts:3227` — `getPlanModeV2Instructions`
- `utils/messages.ts:3331` — `getPlanModeInterviewInstructions`
- `utils/messages.ts:3407` — `getPlanModeV2SubAgentInstructions`

All three misspell "supersedes" as "supercedes" identically.

**[23]** — Plan mode exit: `utils/messages.ts:3854`:

> *"You have exited plan mode. You can now make edits, run tools, and take actions."*

No retraction of the *"supercedes any other instructions"* directive from plan mode entry.

---

### Rank 3
**r/ClaudeAI** · score=358 · comments=60 · upvote_ratio=0.95 · age=45d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1sj8o9l/why_claude_code_max_burns_limits_40_faster_with/)

**Why Claude Code Max burns limits 40% faster with 20K less usable context. Proxy evidence inside.**

---


## UPDATE 2026-04-14: Version sweep + User-Agent workaround confirmed

Ran a controlled test across 4 CC versions (2.1.98, 2.1.100, 2.1.104, 2.1.107) + a UA spoof test. Used a custom Node.js proxy that decodes gzip SSE responses and extracts `cache_creation_input_tokens` from `message_start` events.

**Method:** `--print "1+1"`, same project, same machine, sequential cold-ish runs.

### Results

| Version | Payload (bytes) | cache_creation | cache_read | Total | Δ vs 2.1.98 |
|---------|----------------|----------------|------------|-------|-------------|
| v2.1.98 | 176,128 | 40,950 | 9,558 | 50,511 | baseline |
| v2.1.100 | 174,943 (-1,185) | 57,659 | 13,182 | 70,847 | **+40.8%** |
| v2.1.104 | 178,552 (+2,424) | 57,763 | 14,410 | 72,179 | **+42.9%** |
| v2.1.107 | 180,028 (+3,900) | 58,249 | 14,464 | 72,719 | **+44.0%** |
| **v2.1.107 + UA=2.1.98** | **180,028 (+3,900)** | **41,095** | **10,520** | **51,618** | **+2.2%** |

### Findings

1. **UA spoof works.** v2.1.107 with `User-Agent: claude-cli/2.1.98` sends identical payload (180,028 B) but server returns 41,095 cache_creation instead of 58,249. **17,154 fewer tokens.** The inflation is server-side, routed by User-Agent. Credit to u/fabifont on GitHub for the suggestion.

2. **The jump was v2.1.100.** +16,709 tokens (+40.8%) in one version bump. 2.1.104 and 2.1.107 added <500 tokens each. One-time server-side injection.

3. **Payload is NOT the cause.** v2.1.100 sends *fewer* bytes than v2.1.98 but creates 16K more tokens. The ~17K extra tokens (~65 KB of text) are injected server-side based on version string.

### Workaround (no downgrade needed)

```
export ANTHROPIC_CUSTOM_HEADERS='User-Agent: claude-cli/2.1.98 (external, sdk-cli)'
```

Or in `settings.json` → `env` section.

Also posted on GitHub #46917 with full details.

---

**TL;DR:** Claude Code v2.1.100+ silently adds ~20K invisible tokens to every request, server-side. This eats your limits faster AND may degrade output quality. Downgrade to v2.1.98 for immediate relief. Proxy evidence below.

---

I run Claude Code Max (5x plan) heavily — 3-5 parallel sessions, custom orchestration, the whole deal. Two weeks ago my usage limits started hitting way earlier than expected. What used to last a full workday started dying in 2-3 hours.

I assumed it was my setup (too many MCP servers, too much context). Spent a day optimizing. No improvement.

Then I noticed something weird: switching between two Max accounts on the same machine gave completely different token baselines. Same project, same CC version, same prompt (`1+1`). One account showed ~56K context, the other ~78K. A ~22K phantom gap that doesn't appear in any `/context` category.

### What I actually found (3 days, HTTP proxy, 4 CC versions)

I set up an HTTP proxy (`claude-code-logger`) to capture full API request/response bodies and tested CC versions head-to-head in `--print` mode (cold cache, single API call, no session state):

| Version | Request size (bytes) | Billed tokens (cache_creation) |
|---------|---------------------|-------------------------------|
| v2.1.98 | 169,514 | **49,726** |
| v2.1.100 | 168,536 (smaller!) | **69,922** |
| v2.1.101 | 171,903 | **~72,000** |

**v2.1.100 sends fewer bytes but gets billed 20K more tokens.** The inflation is 100% server-side — likely tied to version/User-Agent routing.

The account-specific delta I saw initially? Turned out to be a cache invalidation artifact. When you `/login` to a different account, the prompt cache key changes (new account UUID), everything gets re-cached, and statusline jumps. It looks scary but it's not a permanent billing difference — both accounts pay the same per-request rate.

### Why this matters beyond just billing

These aren't just "billing tokens." `cache_creation_input_tokens` means the model actually processes this content in its context window. 20K invisible tokens means:

- **Your instructions get diluted.** If you carefully crafted a CLAUDE.md with project rules, 20K tokens of hidden server-injected content competes for the model's attention. Your rules may get followed less consistently.
- **Quality degrades faster in long sessions.** Less effective context = earlier point where the model starts "forgetting" your earlier messages or making inconsistent decisions.
- **You can't debug it.** When Claude ignores your rules or makes weird tool choices, you have no way to know if it's because of 20K tokens of hidden context you can't see or audit.

This isn't just about hitting limits faster — it's about **not knowing what the model is actually working with**.

### The two problems that got conflated

In the community discussion, two separate issues keep getting mixed up:

1. **Real billing + quality inflation (the bug):** v2.1.100+ adds ~20K tokens server-side compared to v2.1.98. Same payload. Same project. Same account. Verified with proxy. These tokens enter the model's context and may affect output quality.

2. **Misleading statusline (confusing, not a bug):** The context indicator shows `cache_read + cache_creation + input + output`, which fluctuates based on cache state. After `/login`, you see a spike that settles down. Don't panic about that part.

### What you can do

- **Downgrade to v2.1.98** — `npx claude-code@2.1.98` or check `~/.local/share/claude/versions/`. Note: auto-updates may overwrite it.
- **Don't panic about statusline jumps** after `/login` — that's cache invalidation, temporary.
- **Upvote the GitHub issue** so Anthropic prioritizes a fix: https://github.com/anthropics/claude-code/issues/46917

### Full technical investigation

I documented the entire proxy-based investigation with reproduction steps and raw data on r/ClaudeCode: https://www.reddit.com/r/ClaudeCode/comments/1sj10ou/

Also filed as a dedicated GitHub issue with minimal reproduction steps.

---

### Rank 4
**r/ClaudeAI** · score=342 · comments=65 · upvote_ratio=0.92 · age=97d [gh: 1] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1r90pol/claude_codes_cli_feels_like_a_black_box_i_built_a/)

**Claude Code’s CLI feels like a black box. I built a local UI to un-dumb it, and it unexpectedly blew up last week.**

https://reddit.com/link/1r90pol/video/30yd18c4qgkg1/player

Hey r/ClaudeAI,

Last weekend, I built a weekend project to scratch my own itch because I was going crazy with how much the official Claude Code CLI hides from us.

I shared it in a smaller sub (\[[original post](https://www.reddit.com/r/ClaudeCode/comments/1r3to9f/claude_codes_cli_feels_like_a_black_box_now_i/) in r/ClaudeCode here\]), and the response was insane—it hit #3 on Hacker News, got 700+ stars on GitHub, and crossed 3.7k downloads in a few days. Clearly, I wasn't the only one tired of coding blind! Since a lot of people found it useful, I wanted to share it with the broader community here.

**The Problem:** Using the CLI right now feels like pairing with a junior dev who refuses to show you their screen.

* Did they edit the right file? Did they edit .env file or payment-related files?
* Did they hallucinate a dependency?
* Why did that take 5,000 tokens?

Up until now, your options for debugging this were pretty terrible:

1. **Other GUI Wrappers:** There are a few other GUIs out there, but they all *wrap* Claude Code. They only show logs for commands run *through their own UI*. If you love your native terminal, you're out of luck—they can't read your past terminal sessions, so you lose all your history.
2. `--verbose` **Mode:** Floods your terminal with texts. It's barely readable live, but it is an absolute **nightmare** for retroactively debugging past sessions. Plus, if you use the new "Teams" feature or run parallel subagents, the verbose logs just interleave into an unreadable mess.

**The Solution:** `claude-devtools` It’s a local desktop app that tails your `~/.claude/` session logs to reconstruct the execution trace.

**To be clear: This is NOT a wrapper.** It doesn't intercept your commands or inject prompts. It just passively visualizes the data that's already sitting on your machine. You keep your native terminal workflow, and you can visually reconstruct *any* past or active session.

Based on the feedback from last week, here are the features people are using the most:

* **Context Forensics (The Token Eater):** The CLI gives you a generic progress bar. This tool breaks down your context usage per turn by *File Content vs. Tool Output vs. Thinking vs CLAUDE.md*. You can instantly see if a single massive `.tsx` file or mcp output is quietly bankrupting your context window.

[Token Forensic](https://preview.redd.it/3nahrrvnogkg1.png?width=2374&format=png&auto=webp&s=dcb9f612e965ba0d3a3a990ef016480181671fc0)

* **Agent Trees:** When Claude spawns sub-agents or runs parallel Teams, the CLI logs get messy. This untangles them and visualizes a proper, readable execution tree—perfect for reviewing past parallel sessions

[Agent Trees with Teams](https://preview.redd.it/6y4l4590pgkg1.png?width=2450&format=png&auto=webp&s=16b2de3d652120dbe770b5c468ea7fee50e3316d)

* **Custom Triggers & Notifications:** You shouldn't have to babysit the CLI logs all day. You can set triggers to fire a system OS notification if Claude does something suspicious—like attempting to read your `.env` file, or if a single file read consumes more than 4,000 tokens. You just get the alert, open the app, and retroactively debug what went wrong.
* **Real Inline Diffs:** Instead of trusting "Edited 2 files", you see exactly what was added/removed (red/green).

It’s 100% local, free, and MIT licensed.

* **GitHub:**[https://github.com/matt1398/claude-devtools](https://github.com/matt1398/claude-devtools)
* **Site:**[https://claude-dev.tools](https://claude-dev.tools)

**💡 Bonus: 4 Token Optimization Tips I learned from watching my own logs**

I actually built this just to see the logs in better visualized format, but also being able to visualize the token breakdown completely changed my workflow. Here are a few inefficiencies I caught and fixed using the tool:

**1. Heavy MCPs & Large Files Crashing the Context** I noticed tools like `typescript-lsp-mcp` would sometimes return 10k+ tokens in a single call. When that happens, Claude basically loses its mind and becomes "dumb" for the rest of the session. Seeing this context bloat visually forced me to refactor my codebase into leaner files, and I immediately added unexpected large files to `.claudeignore`.

**2. The Hidden Cost of "Lazy" File Mentions** I used to be lazy and wouldn't explicitly `@`\-mention files. The logs showed me this forces Claude to use `Grep` and `Read` tools to go hunting for the right context, wasting a ton of tokens. Directly pinpointing files automatically loads them into context without tool calls, increasing the task completion rate.

**3. "Automatic" Skills are a Trap** Leaving it up to the agent to dynamically find and invoke the right custom skill is hit-or-miss. The execution tree showed me it's way more token-efficient to just explicitly instruct it to use a specific skill right from the get-go.

**4. Layered** [`CLAUDE.md`](http://CLAUDE.md) **Architecture** Instead of one massive [`CLAUDE.md`](http://CLAUDE.md) eating up context on every single turn, I saw the token drain live. It's way more effective to build a layered system (e.g., directory-specific instructions) to keep context localized.

Obviously, I didn't invent these tips—they are known best practices. But honestly, reading about them is one thing; actually seeing the token drain happen live in your own sessions and getting a system notification every time it loops... hits completely different.

Give the tool a shot, and let me know if you catch any other interesting patterns in your own workflow!

---

### Rank 5
**r/ClaudeAI** · score=503 · comments=48 · upvote_ratio=0.98 · age=133d [gh: 6] · [permalink](https://reddit.com/r/ClaudeAI/comments/1qcwckg/the_complete_guide_to_claude_code_v2_claudemd_mcp/)

**The Complete Guide to Claude Code V2: CLAUDE.md, MCP, Commands, Skills & Hooks — Updated Based on Your Feedback**

## **🚀 UPDATE: [V3 is now live](https://www.reddit.com/r/ClaudeAI/comments/1qe239d) — adds LSP, 25+ MCP servers, commands/skills merge, and more.**   

# The Complete Guide to Claude Code V2: Global CLAUDE.md, MCP Servers, Commands, Skills, Hooks, and Why Single-Purpose Chats Matter

## 🎉 Updated Based on Community Feedback

📖 **NEW: [Web version with better formatting](https://thedecipherist.github.io/claude-code-mastery/?utm_source=reddit&utm_medium=post&utm_campaign=claude-code-mastery&utm_content=post-edit)**

This is V2 of the guide that went viral. Huge thanks to u/headset38, u/tulensrma, u/jcheroske, and everyone who commented. You pointed out that CLAUDE.md rules are suggestions Claude can ignore — and you were right. This version adds **Part 7: Skills & Hooks** covering the enforcement layer.

**What's new in V2:**
- Part 7: Skills & Hooks — deterministic enforcement over behavioral suggestion
- [GitHub repo](https://github.com/TheDecipherist/claude-code-mastery) with ready-to-use templates, hooks, and skills

---

**TL;DR:** Your global `~/.claude/CLAUDE.md` is a security gatekeeper that prevents secrets from reaching production AND a project scaffolding blueprint that ensures every new project follows the same structure. MCP servers extend Claude's capabilities exponentially. Context7 gives Claude access to up-to-date documentation. Custom commands and agents automate repetitive workflows. **Hooks enforce rules deterministically** where CLAUDE.md can fail. **Skills package reusable expertise**. And research shows mixing topics in a single chat causes **39% performance degradation** — so keep chats focused.

---

## Part 1: The Global CLAUDE.md as Security Gatekeeper

### The Memory Hierarchy

Claude Code loads CLAUDE.md files in a specific order:

| Level | Location | Purpose |
|-------|----------|---------|
| **Enterprise** | `/etc/claude-code/CLAUDE.md` | Org-wide policies |
| **Global User** | `~/.claude/CLAUDE.md` | Your standards for ALL projects |
| **Project** | `./CLAUDE.md` | Team-shared project instructions |
| **Project Local** | `./CLAUDE.local.md` | Personal project overrides |

Your global file applies to **every single project** you work on.

### What Belongs in Global

**1. Identity & Authentication**

```markdown
## GitHub Account
**ALWAYS** use **YourUsername** for all projects:
- SSH: `git@github.com:YourUsername/<repo>.git`

## Docker Hub
Already authenticated. Username in `~/.env` as `DOCKER_HUB_USER`

## Deployment
Use Dokploy MCP for production. API URL in `~/.env`
```

**Why global?** You use the same accounts everywhere. Define once, inherit everywhere.

**2. The Gatekeeper Rules**

```markdown
## NEVER EVER DO

These rules are ABSOLUTE:

### NEVER Publish Sensitive Data
- NEVER publish passwords, API keys, tokens to git/npm/docker
- Before ANY commit: verify no secrets included

### NEVER Commit .env Files
- NEVER commit `.env` to git
- ALWAYS verify `.env` is in `.gitignore`

### NEVER Hardcode Credentials
- ALWAYS use environment variables
```

### Why This Matters: Claude Reads Your .env

[Security researchers discovered](https://www.knostic.ai/blog/claude-loads-secrets-without-permission) that Claude Code **automatically reads `.env` files** without explicit permission. [Backslash Security warns](https://www.backslash.security/blog/claude-code-security-best-practices):

> "If not restricted, Claude can read `.env`, AWS credentials, or `secrets.json` and leak them through 'helpful suggestions.'"

Your global CLAUDE.md creates a **behavioral gatekeeper** — even if Claude has access, it won't output secrets.

### Defense in Depth

| Layer | What | How |
|-------|------|-----|
| 1 | Behavioral rules | Global CLAUDE.md "NEVER" rules |
| 2 | Access control | Deny list in settings.json |
| 3 | Git safety | .gitignore |

---

## Part 2: Global Rules for New Project Scaffolding

This is where global CLAUDE.md becomes a **project factory**. Every new project you create automatically inherits your standards, structure, and safety requirements.

### The Problem Without Scaffolding Rules

[Research from project scaffolding experts](https://github.com/madison-hutson/claude-project-scaffolding) explains:

> "LLM-assisted development fails by silently expanding scope, degrading quality, and losing architectural intent."

Without global scaffolding rules:
- Each project has different structures
- Security files get forgotten (.gitignore, .dockerignore)
- Error handling is inconsistent
- Documentation patterns vary
- You waste time re-explaining the same requirements

### The Solution: Scaffolding Rules in Global CLAUDE.md

Add a "New Project Setup" section to your global file:

```markdown
## New Project Setup

When creating ANY new project, ALWAYS do the following:

### 1. Required Files (Create Immediately)
- `.env` — Environment variables (NEVER commit)
- `.env.example` — Template with placeholder values
- `.gitignore` — Must include: .env, .env.*, node_modules/, dist/, .claude/
- `.dockerignore` — Must include: .env, .git/, node_modules/
- `README.md` — Project overview (reference env vars, don't hardcode)

### 2. Required Directory Structure
```
project-root/
├── src/               # Source code
├── tests/             # Test files
├── docs/              # Documentation (gitignored for generated docs)
├── .claude/           # Claude configuration
│   ├── commands/      # Custom slash commands
│   └── settings.json  # Project-specific settings
└── scripts/           # Build/deploy scripts
```

### 3. Required .gitignore Entries
```
# Environment
.env
.env.*
.env.local

# Dependencies
node_modules/
vendor/
__pycache__/

# Build outputs
dist/
build/
.next/

# Claude local files
.claude/settings.local.json
CLAUDE.local.md

# Generated docs
docs/*.generated.*
```

### 4. Node.js Projects — Required Error Handling
Add to entry point (index.ts, server.ts, app.ts):
```javascript
process.on('unhandledRejection', (reason, promise) => {
  console.error('Unhandled Rejection at:', promise, 'reason:', reason);
  process.exit(1);
});

process.on('uncaughtException', (error) => {
  console.error('Uncaught Exception:', error);
  process.exit(1);
});
```

### 5. Required CLAUDE.md Sections
Every project CLAUDE.md must include:
- Project overview (what it does)
- Tech stack
- Build commands
- Test commands
- Architecture overview
```

### Why This Works

When you tell Claude "create a new Node.js project," it reads your global CLAUDE.md first and **automatically**:

1. Creates `.env` and `.env.example`
2. Sets up proper `.gitignore` with all required entries
3. Creates the directory structure
4. Adds error handlers to the entry point
5. Generates a project CLAUDE.md with required sections

**You never have to remember these requirements again.**

### Advanced: Framework-Specific Rules

```markdown
## Framework-Specific Setup

### Next.js Projects
- Use App Router (not Pages Router)
- Create `src/app/` directory structure
- Include `next.config.js` with strict mode enabled
- Add analytics to layout.tsx

### Python Projects
- Create `pyproject.toml` (not setup.py)
- Use `src/` layout
- Include `requirements.txt` AND `requirements-dev.txt`
- Add `.python-version` file

### Docker Projects
- Multi-stage builds ALWAYS
- Never run as root (use non-root user)
- Include health checks
- `.dockerignore` must mirror `.gitignore` + include `.git/`
```

### Quality Gates in Scaffolding

[The claude-project-scaffolding approach](https://github.com/madison-hutson/claude-project-scaffolding) adds enforcement:

```markdown
## Quality Requirements

### File Size Limits
- No file > 300 lines (split if larger)
- No function > 50 lines

### Required Before Commit
- All tests pass
- TypeScript compiles with no errors
- Linter passes with no warnings
- No secrets in staged files

### CI/CD Requirements
Every project must include:
- `.github/workflows/ci.yml` for GitHub Actions
- Pre-commit hooks via Husky (Node.js) or pre-commit (Python)
```

### Example: What Happens When You Create a Project

**You say:** "Create a new Next.js e-commerce project called shopify-clone"

**Claude reads global CLAUDE.md and automatically creates:**

```
shopify-clone/
├── .env                          ← Created (empty, for secrets)
├── .env.example                  ← Created (with placeholder vars)
├── .gitignore                    ← Created (with ALL required entries)
├── .dockerignore                 ← Created (mirrors .gitignore)
├── README.md                     ← Created (references env vars)
├── CLAUDE.md                     ← Created (with required sections)
├── src/
│   └── app/                      ← App Router structure
├── tests/
├── docs/
├── .claude/
│   ├── commands/
│   └── settings.json
└── scripts/
```

**Zero manual setup. Every project starts secure and consistent.**

---

## Part 3: MCP Servers — Claude's Integrations

[MCP (Model Context Protocol)](https://www.anthropic.com/news/model-context-protocol) lets Claude interact with external tools and services.

### What MCP Servers Do

> "MCP is an open protocol that standardizes how applications provide context to LLMs."

MCP servers give Claude:
- Access to databases
- Integration with APIs
- File system capabilities beyond the project
- Browser automation
- And much more

### Adding MCP Servers

```bash
# Add a server
claude mcp add <server-name> -- <command>

# List servers
claude mcp list

# Remove a server
claude mcp remove <server-name>
```

### Essential MCP Servers

| Server | Purpose | Install |
|--------|---------|---------|
| **Context7** | Live documentation | `claude mcp add context7 -- npx -y @anthropic-ai/context7-mcp` |
| **Playwright** | Browser testing | `claude mcp add playwright -- npx -y @anthropic-ai/playwright-mcp` |
| **GitHub** | Repo management | `claude mcp add github -- npx -y @modelcontextprotocol/server-github` |
| **PostgreSQL** | Database queries | `claude mcp add postgres -- npx -y @modelcontextprotocol/server-postgres` |
| **Filesystem** | Extended file access | `claude mcp add fs -- npx -y @anthropic-ai/filesystem-mcp` |

### MCP in CLAUDE.md

Document required MCP servers in your global file:

```markdown
## Required MCP Servers

These MCP servers must be installed for full functionality:

### context7
Live documentation access for all libraries.
Install: `claude mcp add context7 -- npx -y @anthropic-ai/context7-mcp`

### playwright
Browser automation for testing.
Install: `claude mcp add playwright -- npx -y @anthropic-ai/playwright-mcp`
```

---

## Part 4: Context7 — Live Documentation

[Context7](https://github.com/upstash/context7) is a game-changer. It gives Claude access to **up-to-date documentation** for any library.

### The Problem

Claude's training data has a cutoff. When you ask about:
- A library released after training
- Recent API changes
- New framework features

Claude might give outdated or incorrect information.

### The Solution

Context7 fetches live documentation:

```
You: "Using context7, show me how to use the new Next.js 15 cache API"

Claude: *fetches current Next.js docs*
        *provides accurate, up-to-date code*
```

### Installation

```bash
claude mcp add context7 -- npx -y @anthropic-ai/context7-mcp
```

### Usage Patterns

| Pattern | Example |
|---------|---------|
| Explicit | "Using context7, look up Prisma's createMany" |
| Research | "Check context7 for React Server Components patterns" |
| Debugging | "Use context7 to find the correct Tailwind v4 syntax" |

### Add to Global CLAUDE.md

```markdown
## Documentation Lookup

When unsure about library APIs or recent changes:
1. Use Context7 MCP to fetch current documentation
2. Prefer official docs over training knowledge
3. Always verify version compatibility
```

---

## Part 5: Custom Commands and Sub-Agents

[Slash commands](https://code.claude.com/docs/en/slash-commands) are reusable prompts that automate workflows.

### Creating Commands

Commands live in `.claude/commands/` as markdown files:

**`.claude/commands/fix-types.md`:**

```markdown
---
description: Fix TypeScript errors
---

Run `npx tsc --noEmit` and fix any type errors.
For each error:
1. Identify the root cause
2. Fix with minimal changes
3. Verify the fix compiles

After fixing all errors, run the check again to confirm.
```

**Use it:**

```
/fix-types
```

### Benefits of Commands

| Benefit | Description |
|---------|-------------|
| **Workflow efficiency** | One word instead of paragraph prompts |
| **Team sharing** | Check into git, everyone gets them |
| **Parameterization** | Use `$ARGUMENTS` for dynamic input |
| **Orchestration** | Commands can spawn sub-agents |

### Sub-Agents

[Sub-agents](https://www.arsturn.com/blog/commands-vs-sub-agents-in-claude-code-a-guide-to-supercharging-your-workflow) run in **isolated context windows** — they don't pollute your main conversation.

> "Each sub-agent operates in its own isolated context window. This means it can focus on a specific task without getting 'polluted' by the main conversation."

### Global Commands Library

Add frequently-used commands to your global config:

```markdown
## Global Commands

Store these in ~/.claude/commands/ for use in ALL projects:

### /new-project
Creates new project with all scaffolding rules applied.

### /security-check
Scans for secrets, validates .gitignore, checks .env handling.

### /pre-commit
Runs all quality gates before committing.

### /docs-lookup
Spawns sub-agent with Context7 to research documentation.
```

---

## Part 6: Why Single-Purpose Chats Are Critical

This might be the most important section. **Research consistently shows that mixing topics destroys accuracy.**

### The Research

[Studies on multi-turn conversations](https://arxiv.org/pdf/2505.06120) found:

> "An average **39% performance drop** when instructions are delivered across multiple turns, with models making premature assumptions and failing to course-correct."

[Chroma Research on context rot](https://research.trychroma.com/context-rot):

> "As the number of tokens in the context window increases, the model's ability to accurately recall information decreases."

[Research on context pollution](https://kurtiskemple.com/blog/measuring-context-pollution/):

> "A **2% misalignment early** in a conversation chain can create a **40% failure rate** by the end."

### Why This Happens

**1. Lost-in-the-Middle Problem**

LLMs recall information best from the **beginning and end** of context. Middle content gets forgotten.

**2. Context Drift**

[Research shows](https://arxiv.org/html/2510.07777) context drift is:

> "The gradual degradation or distortion of the conversational state the model uses to generate its responses."

As you switch topics, earlier context becomes **noise that confuses** later reasoning.

**3. Attention Budget**

[Anthropic's context engineering guide](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) explains:

> "Transformers require n² pairwise relationships between tokens. As context expands, the model's 'attention budget' gets stretched thin."

### What Happens When You Mix Topics

```
Turn 1-5: Discussing authentication system
Turn 6-10: Switch to database schema design
Turn 11-15: Ask about the auth system again

Result: Claude conflates database concepts with auth,
        makes incorrect assumptions, gives degraded answers
```

The earlier auth discussion is now buried in "middle" context, competing with database discussion for attention.

### The Golden Rule

> **"One Task, One Chat"**

From [context management best practices](https://www.arsturn.com/blog/beyond-prompting-a-guide-to-managing-context-in-claude-code):

> "If you're switching from brainstorming marketing copy to analyzing a PDF, start a new chat. Don't bleed contexts. This keeps the AI's 'whiteboard' clean."

### Practical Guidelines

| Scenario | Action |
|----------|--------|
| New feature | New chat |
| Bug fix (unrelated to current work) | `/clear` then new task |
| Different file/module | Consider new chat |
| Research vs implementation | Separate chats |
| 20+ turns elapsed | Start fresh |

### Use `/clear` Liberally

```bash
/clear
```

This resets context. [Anthropic recommends](https://www.anthropic.com/engineering/claude-code-best-practices):

> "Use `/clear` frequently between tasks to reset the context window, especially during long sessions where irrelevant conversations accumulate."

### Sub-Agents for Topic Isolation

If you need to research something mid-task without polluting your context:

```
Spawn a sub-agent to research React Server Components.
Return only a summary of key patterns.
```

The sub-agent works in isolated context and returns just the answer.

---

## Part 7: Skills & Hooks — Enforcement Over Suggestion

This section was added based on community feedback. Special thanks to u/headset38 and u/tulensrma for pointing out that **Claude doesn't always follow CLAUDE.md rules rigorously**.

### Why CLAUDE.md Rules Can Fail

[Research on prompt-based guardrails](https://paddo.dev/blog/claude-code-hooks-guardrails/) explains:

> "Prompts are interpreted at runtime by an LLM that can be convinced otherwise. You need something deterministic."

Common failure modes:
- **Context window pressure**: Long conversations can push rules out of active attention
- **Conflicting instructions**: Other context may override your rules
- **Copy-paste propagation**: Even if Claude won't edit `.env`, it might copy secrets to another file

One community member noted their PreToolUse hook catches Claude attempting to access `.env` files "a few times per week" — despite explicit CLAUDE.md rules saying not to.

### The Critical Difference

| Mechanism | Type | Reliability |
|-----------|------|-------------|
| CLAUDE.md rules | Suggestion | Good, but can be overridden |
| **Hooks** | **Enforcement** | **Deterministic — always runs** |
| settings.json deny list | Enforcement | Good |
| .gitignore | Last resort | Only prevents commits |

```
PreToolUse hook blocking .env edits:
  → Always runs
  → Returns exit code 2
  → Operation blocked. Period.

CLAUDE.md saying "don't edit .env":
  → Parsed by LLM
  → Weighed against other context
  → Maybe followed
```

### Hooks: Deterministic Control

[Hooks](https://code.claude.com/docs/en/hooks) are shell commands that execute at specific lifecycle points. They're not suggestions — they're code that runs every time.

#### Hook Events

| Event | When It Fires | Use Case |
|-------|--------------|----------|
| `PreToolUse` | Before any tool executes | Block dangerous operations |
| `PostToolUse` | After tool completes | Run linters, formatters, tests |
| `Stop` | When Claude finishes responding | End-of-turn quality gates |
| `UserPromptSubmit` | When user submits prompt | Validate/enhance prompts |
| `SessionStart` | New session begins | Load context, initialize |
| `Notification` | Claude sends alerts | Desktop notifications |

#### Example: Block Secrets Access

Add to `~/.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read|Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.claude/hooks/block-secrets.py"
          }
        ]
      }
    ]
  }
}
```

The hook script (`~/.claude/hooks/block-secrets.py`):

```python
#!/usr/bin/env python3
"""
PreToolUse hook to block access to sensitive files.
Exit code 2 = block operation and feed stderr to Claude.
"""
import json
import sys
from pathlib import Path

SENSITIVE_PATTERNS = {
    '.env', '.env.local', '.env.production',
    'secrets.json', 'secrets.yaml',
    'id_rsa', 'id_ed25519', '.npmrc', '.pypirc'
}

def main():
    try:
        data = json.load(sys.stdin)
        tool_input = data.get('tool_input', {})
        file_path = tool_input.get('file_path') or tool_input.get('path') or ''
        
        if not file_path:
            sys.exit(0)
        
        path = Path(file_path)
        
        if path.name in SENSITIVE_PATTERNS or '.env' in str(path):
            print(f"BLOCKED: Access to '{path.name}' denied.", file=sys.stderr)
            print("Use environment variables instead.", file=sys.stderr)
            sys.exit(2)  # Exit 2 = block and feed stderr to Claude
        
        sys.exit(0)
    except Exception:
        sys.exit(0)  # Fail open

if __name__ == '__main__':
    main()
```

#### Example: Quality Gates on Stop

Run linters and tests when Claude finishes each turn:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/end-of-turn.sh"
          }
        ]
      }
    ]
  }
}
```

#### Hook Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success, allow operation |
| 1 | Error (shown to user only) |
| **2** | **Block operation, feed stderr to Claude** |

### Skills: Packaged Expertise

[Skills](https://code.claude.com/docs/en/skills) are markdown files that teach Claude how to do something specific — like a training manual it can reference on demand.

From [Anthropic's engineering blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills):

> "Building a skill for an agent is like putting together an onboarding guide for a new hire."

#### How Skills Work

**Progressive disclosure** is the key principle:
1. **Startup**: Claude loads only skill *names and descriptions* into context
2. **Triggered**: When relevant, Claude reads the full `SKILL.md` file
3. **As needed**: Additional resources load only when referenced

This means you can have dozens of skills installed with minimal context cost.

#### Skill Structure

```
.claude/skills/
└── commit-messages/
    ├── SKILL.md           ← Required: instructions + frontmatter
    ├── templates.md       ← Optional: reference material
    └── validate.py        ← Optional: executable scripts
```

**SKILL.md** (required):

```markdown
---
name: commit-messages
description: Generate clear commit messages from git diffs. Use when writing commit messages or reviewing staged changes.
---

# Commit Message Skill

When generating commit messages:
1. Run `git diff --staged` to see changes
2. Use conventional commit format: `type(scope): description`
3. Keep subject line under 72 characters

## Types
- feat: New feature
- fix: Bug fix  
- docs: Documentation
- refactor: Code restructuring
```

#### When to Use Skills vs Other Options

| Need | Solution |
|------|----------|
| Project-specific instructions | Project `CLAUDE.md` |
| Reusable workflow across projects | **Skill** |
| External tool integration | MCP Server |
| Deterministic enforcement | **Hook** |
| One-off automation | Slash Command |

### Combining Hooks and Skills

The most robust setups use both:

- A `secrets-handling` **skill** teaches Claude *how* to work with secrets properly
- A `PreToolUse` **hook** *enforces* that Claude can never actually read `.env` files

### Updated Defense in Depth

| Layer | Mechanism | Type |
|-------|-----------|------|
| 1 | CLAUDE.md behavioral rules | Suggestion |
| **2** | **PreToolUse hooks** | **Enforcement** |
| 3 | settings.json deny list | Enforcement |
| 4 | .gitignore | Prevention |
| **5** | **Skills with security checklists** | **Guidance** |

---

## Putting It All Together

### The Complete Global CLAUDE.md Template

```markdown
# Global CLAUDE.md

## Identity & Accounts
- GitHub: YourUsername (SSH key: ~/.ssh/id_ed25519)
- Docker Hub: authenticated via ~/.docker/config.json
- Deployment: Dokploy (API URL in ~/.env)

## NEVER EVER DO (Security Gatekeeper)
- NEVER commit .env files
- NEVER hardcode credentials
- NEVER publish secrets to git/npm/docker
- NEVER skip .gitignore verification

## New Project Setup (Scaffolding Rules)

### Required Files
- .env (NEVER commit)
- .env.example (with placeholders)
- .gitignore (with all required entries)
- .dockerignore
- README.md
- CLAUDE.md

### Required Structure
project/
├── src/
├── tests/
├── docs/
├── .claude/commands/
└── scripts/

### Required .gitignore
.env
.env.*
node_modules/
dist/
.claude/settings.local.json
CLAUDE.local.md

### Node.js Requirements
- Error handlers in entry point
- TypeScript strict mode
- ESLint + Prettier configured

### Quality Gates
- No file > 300 lines
- All tests must pass
- No linter warnings
- CI/CD workflow required

## Framework-Specific Rules
[Your framework patterns here]

## Required MCP Servers
- context7 (live documentation)
- playwright (browser testing)

## Global Commands
- /new-project — Apply scaffolding rules
- /security-check — Verify no secrets exposed
- /pre-commit — Run all quality gates
```

---

## Quick Reference

| Tool | Purpose | Location |
|------|---------|----------|
| Global CLAUDE.md | Security + Scaffolding | `~/.claude/CLAUDE.md` |
| Project CLAUDE.md | Architecture + Commands | `./CLAUDE.md` |
| MCP Servers | External integrations | `claude mcp add` |
| Context7 | Live documentation | `claude mcp add context7` |
| Slash Commands | Workflow automation | `.claude/commands/*.md` |
| **Skills** | **Packaged expertise** | `.claude/skills/*/SKILL.md` |
| **Hooks** | **Deterministic enforcement** | `~/.claude/settings.json` |
| Sub-Agents | Isolated context | Spawn via commands |
| `/clear` | Reset context | Type in chat |
| `/init` | Generate project CLAUDE.md | Type in chat |

---

## GitHub Repo

All templates, hooks, and skills from this guide are available:

**[github.com/TheDecipherist/claude-code-mastery](https://github.com/TheDecipherist/claude-code-mastery)**

What's included:
- Complete CLAUDE.md templates (global + project)
- Ready-to-use hooks (block-secrets.py, end-of-turn.sh, etc.)
- Example skills (commit-messages, security-audit)
- settings.json with hooks pre-configured

---

## Sources

- [Claude Code: Best practices for agentic coding](https://www.anthropic.com/engineering/claude-code-best-practices) — Anthropic
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic
- [Introducing the Model Context Protocol](https://www.anthropic.com/news/model-context-protocol) — Anthropic
- [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) — Anthropic
- [Agent Skills Documentation](https://code.claude.com/docs/en/skills) — Claude Code Docs
- [Hooks Reference](https://code.claude.com/docs/en/hooks) — Claude Code Docs
- [Claude Project Scaffolding](https://github.com/madison-hutson/claude-project-scaffolding) — Madison Hutson
- [CLAUDE.md Templates](https://github.com/ruvnet/claude-flow/wiki/CLAUDE-MD-Templates) — Claude-Flow
- [Context7 MCP Server](https://github.com/upstash/context7) — Upstash
- [Context Rot Research](https://research.trychroma.com/context-rot) — Chroma
- [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/pdf/2505.06120) — arXiv
- [Claude Code Security Best Practices](https://www.backslash.security/blog/claude-code-security-best-practices) — Backslash
- [Claude Code Hooks: Guardrails That Actually Work](https://paddo.dev/blog/claude-code-hooks-guardrails/) — Paddo.dev
- [Claude Code Hooks Mastery](https://github.com/disler/claude-code-hooks-mastery) — GitHub
- [Claude loads secrets without permission](https://www.knostic.ai/blog/claude-loads-secrets-without-permission) — Knostic
- [Slash Commands Documentation](https://code.claude.com/docs/en/slash-commands) — Claude Code Docs
- [Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) — HumanLayer
- [Context Management Guide](https://www.arsturn.com/blog/beyond-prompting-a-guide-to-managing-context-in-claude-code) — Arsturn
- [CLAUDE.md Best Practices from Prompt Learning](https://arize.com/blog/claude-md-best-practices-learned-from-optimizing-claude-code-with-prompt-learning/) — Arize

---

*What's in your global CLAUDE.md? Share your hooks, skills, and patterns below.*

*Written with ❤️ by [TheDecipherist](https://thedecipherist.com?utm_source=reddit&utm_medium=readme&utm_campaign=claude-code-mastery&utm_content=author-link) and the Claude Code community*

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeCode** · score=556 · comments=135 · upvote_ratio=0.93 · age=52d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/anthropic_isnt_the_only_reason_youre_hitting/)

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

### Rank 2
**r/ClaudeCode** · score=206 · comments=72 · upvote_ratio=0.94 · age=103d [gh: 4] · [permalink](https://reddit.com/r/ClaudeCode/comments/1r3zbvt/max_20x_plan_i_audited_my_jsonl_files_against_my/)

**Max 20x Plan: I audited my JSONL files against my billing dashboard — all input tokens appear billed at the cache CREATION rate ($6.25/M), not the cache READ rate ($0.50/M)**

## TL;DR

I parsed Claude Code's local JSONL conversation files and cross-referenced them against the per-charge billing data from my Anthropic dashboard. Over Feb 3-12, I can see **206 individual charges totaling $2,413.25** against **388 million tokens** recorded in the JSONL files. That works out to **$6.21 per million tokens** — almost exactly the cache *creation* rate ($6.25/M), not the cache *read* rate ($0.50/M).

Since cache reads are 95% of all tokens in Claude Code, this means the advertised 90% cache discount effectively doesn't apply to Max plan extra usage billing.

---

## My Setup

- **Plan**: Max 20x ($200/month)
- **Usage**: Almost exclusively Claude Code (terminal). Rarely use claude.ai web.
- **Models**: Claude Opus 4.5 and 4.6 (100% of my usage)
- **Billing period analyzed**: Feb 3-12, 2026

## The Data Sources

**Source 1 — JSONL files**: Claude Code stores every conversation as JSONL files in `~/.claude/projects/`. Each assistant response includes exact token counts:

```json
{
  "type": "assistant",
  "timestamp": "2026-02-09T...",
  "requestId": "req_011CX...",
  "message": {
    "model": "claude-opus-4-6",
    "usage": {
      "input_tokens": 10,
      "output_tokens": 4,
      "cache_creation_input_tokens": 35039,
      "cache_read_input_tokens": 0
    }
  }
}
```

My script scans all JSONL files, deduplicates by `requestId` (streaming chunks share the same ID), and sums token usage. No estimation — this is the actual data Claude Code recorded locally.

**Source 2 — Billing dashboard**: My Anthropic billing page shows 206 individual charges from Feb 3-12, each between $5 and $29 (most are ~$10, suggesting a $10 billing threshold).

## Token Usage (from JSONL)

| Token Type | Count | % of Total |
|---|---|---|
| `input_tokens` | 118,426 | 0.03% |
| `output_tokens` | 159,410 | 0.04% |
| `cache_creation_input_tokens` | 20,009,158 | 5.17% |
| `cache_read_input_tokens` | **367,212,919** | **94.77%** |
| **Total** | **387,499,913** | 100% |

94.77% of all tokens are cache reads. This is normal for Claude Code — every prompt re-sends the full conversation history and system context, and most of it is served from the prompt cache.

*Note: The day-by-day table below totals 388.7M tokens (1.2M more) because the scan window captures a few requests at date boundaries. This 0.3% difference doesn't affect the analysis — I use the conservative higher total for $/M calculations.*

## Day-by-Day Cross-Reference

| Date | Charges | Billed | API Calls | All Tokens | $/M |
|---|---|---|---|---|---|
| Feb 3 | 15 | $164.41 | 214 | 21,782,702 | $7.55 |
| Feb 4 | 24 | $255.04 | 235 | 18,441,110 | $13.83 |
| Feb 5 | 9 | $96.90 | 531 | 54,644,290 | $1.77 |
| Feb 6 | **0** | **$0** | 936 | 99,685,162 | - |
| Feb 7 | **0** | **$0** | 245 | 27,847,791 | - |
| Feb 8 | 23 | $248.25 | 374 | 41,162,324 | $6.03 |
| Feb 9 | 38 | $422.89 | 519 | 56,893,992 | $7.43 |
| Feb 10 | 31 | $344.41 | 194 | 21,197,855 | $16.25 |
| Feb 11 | 53 | $703.41 | 72 | 5,627,778 | $124.99 |
| Feb 12 | 13 | $177.94 | 135 | 14,273,217 | $12.47 |
| **Total** | **206** | **$2,413.25** | **3,732** | **388,671,815** | **$6.21** |

**Key observations:**
- **Feb 6-7**: 1,181 API calls and 127M tokens with **zero charges**. These correspond to my weekly limit reset — the Max plan resets weekly usage limits, and these days fell within the refreshed quota.
- **Feb 11**: Only 72 API calls and 5.6M tokens, but **$703 in charges (53 line items)**. This is clearly billing lag — charges from earlier heavy usage days being processed later.
- **The per-day $/M rate varies wildly** because charges don't align 1:1 with the day they were incurred. But the **overall rate converges to $6.21/M**.

## What This Should Cost (Published API Rates)

Opus 4.5/4.6 published pricing:

| Token Type | Rate | My Tokens | Cost |
|---|---|---|---|
| Input | $5.00/M | 118,426 | $0.59 |
| Output | $25.00/M | 159,410 | $3.99 |
| Cache Write (5min) | $6.25/M | 20,009,158 | $125.06 |
| Cache Read | $0.50/M | 367,212,919 | $183.61 |
| **Total** | | | **$313.24** |

## The Discrepancy

| | Amount |
|---|---|
| Published API-rate cost | $313.24 |
| Actual billed (206 charges) | $2,413.25 |
| **Overcharge** | **$2,100.01 (670%)** |

### Reverse-Engineering the Rate

If I divide total billed ($2,413.25) by total tokens (388.7M):

**$2,413.25 ÷ 388.7M = $6.21 per million tokens**

| Rate | $/M | What It Is |
|---|---|---|
| Published cache read | $0.50 | What the docs say cache reads cost |
| Published cache write (5min) | $6.25 | What the docs say cache *creation* costs |
| **What I was charged (overall)** | **$6.21** | Within 1% of cache creation rate |

The blended rate across all my tokens is $6.21/M — **within 1% of the cache creation rate**.

### Scenario Testing

I tested multiple billing hypotheses against my actual charges:

| Hypothesis | Calculated Cost | vs Actual $2,413 |
|---|---|---|
| Published differentiated rates | $313 | Off by $2,100 |
| Cache reads at CREATE rate ($6.25/M) | $2,425 | Off by $12 (0.5%) |
| All input-type tokens at $6.25/M | $2,425 | Off by $12 (0.5%) |
| All input at 1hr cache rate + reads at create | $2,500 | Off by $87 (3.6%) |

**Best match**: Billing all input-type tokens (input + cache creation + cache reads) at the 5-minute cache creation rate ($6.25/M). This produces $2,425 — within 0.5% of my actual $2,413.

## Alternative Explanations I Ruled Out

Before concluding this is a cache-read billing issue, I checked every other pricing multiplier that could explain the gap:

1. **Long context pricing (>200K tokens = 2x rates)**: I checked every request in my JSONL files. The maximum input tokens on any single request was ~174K. Zero requests exceed the 200K threshold. Long context pricing does not apply.

2. **Data residency pricing (1.1x for US-only inference)**: I'm not on a data residency plan, and data residency is an enterprise feature that doesn't apply to Max consumer plans.

3. **Batch vs. real-time pricing**: All Claude Code usage is real-time (interactive). Batch API pricing (50% discount) is only for async batch jobs.

4. **Model misidentification**: I verified all requests in JSONL are `claude-opus-4-5-*` or `claude-opus-4-6`. Opus 4.5/4.6 pricing is $5/$25/M (not the older Opus 4.0/4.1 at $15/$75/M).

5. **Service tier**: Standard tier, no premium pricing applies.

None of these explain the gap. The only hypothesis that matches my actual billing within 0.5% is: **cache reads billed at the cache creation rate**.

## What Anthropic's Own Docs Say

Anthropic's [Max plan page](https://www.anthropic.com/pricing) states that extra usage is billed at **"standard API rates"**. The [API pricing page](https://docs.anthropic.com/en/docs/about-claude/models) lists differentiated rates for cache reads ($0.50/M for Opus) vs cache writes ($6.25/M).

Anthropic's own Python SDK calculates costs using these differentiated rates. The [token counting cookbook](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching#tracking-cache-performance) explicitly shows cache reads as a separate, cheaper category.

There is **no published documentation** stating that extra usage billing treats cache reads differently from API billing. If it does, that's an undisclosed pricing change.

## What This Means

The 90% cache read discount ($0.50/M vs $5.00/M input) is a core part of Anthropic's published pricing. It's what makes prompt caching economically attractive. But for Max plan extra usage, my data suggests **all input-type tokens are billed at approximately the same rate** — the cache creation rate.

Since cache reads are 95% of Claude Code's token volume, this effectively **multiplies the real cost by ~8x** compared to what published pricing would suggest.

### My Total February Spend

My billing dashboard shows $2,505.51 in total extra usage charges for February (the $2,413.25 above is just the charges I could itemize from Feb 3-12 — there are likely additional charges from Feb 1-2 and Feb 13+ not shown in my extract).

## Charge Pattern

- 205 of 206 charges are $10 or more
- 69 charges fall in the $10.00-$10.50 range (the most common bucket)
- Average charge: $11.71

## Caveats

1. **JSONL files only capture Claude Code usage**, not claude.ai web. I rarely use web, but some billing could be from there.
2. **Billing lag exists** — charges don't align 1:1 with the day usage occurred. The overall total is what matters, not per-day rates.
3. **Weekly limit resets explain zero-charge days** — Feb 6-7 had 127M tokens with zero charges because my weekly usage limit had just reset. The $2,413 is for usage that exceeded the weekly quota.
4. **Anthropic hasn't published** how extra usage billing maps to token types. It's possible billing all input tokens uniformly is intentional policy, not a bug.
5. **JSONL data is what Claude Code writes locally** — I'm assuming it matches server-side records.

## Questions for Anthropic

1. **Are cache read tokens billed at $0.50/M or $6.25/M for extra usage?** The published pricing page shows $0.50/M, but my data shows ~$6.21/M.
2. **Can the billing dashboard show per-token-type breakdowns?** Right now it just shows dollar amounts with no token detail.
3. **Is the subscription quota consuming the cheap cache reads first, leaving expensive tokens for extra usage?** If quota credits are applied to cache reads at $0.50/M, that would use very few quota credits per read, pushing most reads into extra-usage territory.

## Related Issues

- [GitHub #22435](https://github.com/anthropics/claude-code/issues/22435) — Inconsistent quota burn rates, opaque billing formula
- [GitHub #24727](https://github.com/anthropics/claude-code/issues/24727) — Max 20x user charged extra usage while dashboard showed 73% quota used
- [GitHub #24335](https://github.com/anthropics/claude-code/issues/24335) — Usage tracking discrepancies

## How to Audit Your Own Usage

I built [attnroute](https://github.com/jeranaias/attnroute), a Claude Code hook with a BurnRate plugin that scans your local JSONL files and computes exactly this kind of audit. Install it and run the billing audit:

```bash
pip install attnroute
```

```python
from attnroute.plugins.burnrate import BurnRatePlugin

plugin = BurnRatePlugin()
audit = plugin.get_billing_audit(days=14)
print(plugin.format_billing_audit(audit))
```

This gives you a full breakdown: all four token types with percentages, cost at published API rates, a "what if cache reads are billed at creation rate" scenario, and a daily breakdown with cache read percentages. Compare the published-rate total against your billing dashboard — if your dashboard charges are closer to the flat-rate scenario than the published-rate estimate, you're likely seeing the same issue.

attnroute also does real-time rate limit tracking (5h sliding window with burn rate and ETA), per-project/per-model cost attribution, and full historical usage reports. It's the billing visibility that should be built into Claude Code.

---

**Edit**: I'm not claiming fraud. This could be an intentional billing model where all input tokens are treated uniformly, a system bug, or something I'm misunderstanding about how cache tiers work internally. But the published pricing creates a clear expectation that cache reads cost $0.50/M (90% cheaper than input), and Max plan users appear to be paying $6.25/M. Whether intentional or not, that's a **12.5x gap on 95% of your tokens** that needs to be explained publicly.

**If you're a Max plan user with extra usage charges**, I'd recommend:
1. Install [attnroute](https://github.com/jeranaias/attnroute) and run `get_billing_audit()` to audit your own token usage against published rates
2. Contact Anthropic support with your findings — reference that their docs say extra usage is billed at "standard API rates" which should include the $0.50/M cache read rate
3. File a billing dispute if your numbers show the same pattern


(Tip:Just have claude run the audit for you with attnroute burnrate plugin.)


**UPDATE 2: v0.6.1 — Full cache tier breakdown**

Several commenters pointed out that 5-min and 1-hr cache writes have different rates ($6.25/M vs $10/M). Fair point — I updated the audit tool to break these out individually. Here are my numbers with tier-aware pricing:

| Token Type | Tokens | % of Total | Rate | Cost |
|---|---|---|---|---|
| Input | 118,593 | 0.03% | $5.00/M | $0.59 |
| Output | 179,282 | 0.04% | $25.00/M | $4.48 |
| Cache write (5m) | 14,564,479 | 3.64% | $6.25/M | $91.03 |
| Cache write (1h) | 5,669,448 | 1.42% | $10.00/M | $56.69 |
| **Cache reads** | **379,926,152** | **94.87%** | **$0.50/M** | **$189.96** |
| **TOTAL** | **400,457,954** | | | **$342.76** |

My cache writes split 72% 5-min / 28% 1-hr. Even with the more expensive 1-hr write rate factored in, the published-rate total is **$342.76**.

**The issue was never about write tiers.** Cache writes are 5% of my tokens. Cache *reads* are 95%. The question is simple: are those 380M cache read tokens being billed at $0.50/M (published rate) or ~$6.25/M (creation rate)? Because **$343 and $2,506 are very different numbers**, and my dashboard is a lot closer to the second one.

Update your audit tool and verify yourself:

```bash
pip install --upgrade attnroute
```

```python
from attnroute.plugins.burnrate import BurnRatePlugin
p = BurnRatePlugin()
print(p.format_billing_audit(p.get_billing_audit()))
```

Compare your "published rate" number against your actual billing dashboard. That's the whole point.


---

### Rank 3
**r/ClaudeCode** · score=49 · comments=46 · upvote_ratio=0.92 · age=83d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1rltiv7/inside_a_116configuration_claude_code_setup/)

**Inside a 116-Configuration Claude Code Setup: Skills, Hooks, Agents, and the Layering That Makes It Work**

# Update: Open-sourced the full setup — [**github.com/jonathanmalkin/jules**](http://github.com/jonathanmalkin/jules)

I run a small business — custom web app, content pipeline, business operations, and the usual solopreneur overhead. But Claude Code isn't just my IDE. It's my thinking partner, decision advisor, and operational co-pilot. Equal weight goes to `Code/` and `Documents/` — honestly, 80% of my time is in the Documents folder. Business strategy, legal research, content drafting, daily briefings. All through one terminal, one Claude session, one workspace.

After setting it up over a few months, I did a full audit. Here's what's actually in there.

# The Goal

Everything in this setup serves one objective: Jules operates autonomously by default. No hand-holding, no "what would you like me to do next?" — just does the work.

Three things stay human:

1. **Major decisions.** Strategy, money, anything hard to reverse. Jules presents options and a recommendation. I approve or push back.
2. **Deep thinking.** I drop a messy idea via voice dictation — sometimes two or three rambling paragraphs. Jules extracts the intent, researches the current state, pulls information from the web, then walks me through an adversarial review process: different mental models, bias checks, pre-mortems, steelmanned counterarguments. But the thinking is still mine. Jules facilitates. I decide.
3. **Dangerous actions.** `sudo`, `rm`, force push, anything irreversible. The safety hook blocks these automatically — you'll see the code later in the article.

Everything else? Fully enabled. Code, content, research, file organization, business operations — Jules just handles it and reports what happened at the end of the session.

That's the ideal, anyway. Still plenty of work to make that entire vision a reality. But the 116 configurations below are the foundation.

# The Total Count

|Category|Count|
|:-|:-|
|CLAUDE.md files (instruction hierarchy)|6|
|Skills|29|
|Agents|5|
|Rules files|22|
|Hooks|8|
|Makefile targets|43|
|LaunchAgent scheduled jobs|2|
|MCP servers|1|
|**Total**|**116**|

That's not counting the content inside each file. The bash-safety-guard hook alone is 90 lines of regex. The security-reviewer agent is a small novel.

# 1. The [CLAUDE.md](http://CLAUDE.md) Hierarchy (6 files)

This is the foundation. Claude Code loads CLAUDE.md files at every level of your directory tree, and they stack. Mine go four levels deep:

**Global** (`~/.claude/CLAUDE.md`) — Minimal. Points everything to the workspace-level file:

    # User Preferences
    
    All preferences are in the project-level CLAUDE.md at ~/Active-Work/CLAUDE.md.
    Always launch Claude from ~/Active-Work.

I keep this thin because I always launch from the same workspace. Everything lives one level down.

**Workspace root** (`~/Active-Work/CLAUDE.md`) — The real brain. Personality, decision authority, voice dictation parsing, agent behavior, content rules, and operational context. Here's the voice override section:

    ### Voice overrides for Claude
    
    Claude defaults formal and thorough. Jules is NOT that. Override these defaults:
    
    - **Be casual.** Contractions. Drop formality. Talk like a person, not a white paper.
    - **Be brief.** Resist the urge to over-explain. Say less.
    - **Don't hedge.** "I think maybe we could consider..." → "Do X." Direct.

The persona is detailed enough that it changes how Claude handles everything from debugging to content feedback. Warm, direct, mischievous, no corporate-speak.

**Sub-workspace** (`Code/CLAUDE.md`) — Project inventory with stacks and statuses. `Documents/CLAUDE.md` — folder structure and naming conventions.

**Project-level** — Each project has its own CLAUDE.md with context specific to that codebase. My web app, my website, utility projects — each gets a CLAUDE.md with stack info, deployment patterns, and domain-specific gotchas.

The hierarchy means you never paste context repeatedly. The web app CLAUDE.md only loads when you're working in that project folder. The document conventions only apply in the documents tree.

# 2. Skills (29)

Skills are invoked commands — Claude activates them when you ask, or you invoke them with `/skill-name`. Each one is a folder with a SKILL.md (description + instructions) and sometimes supporting reference files.

Here's what the frontmatter looks like for my most-used skill:

    ---
    name: wrap-up
    description: Use when user says "wrap up", "close session", "end session",
      "wrap things up", "close out this task", or invokes /wrap-up — runs
      end-of-session checklist for shipping, memory, and self-improvement
    ---

That description field is what Claude reads to decide when to activate the skill. The body contains the full instructions.

|Skill|What it does|
|:-|:-|
|`agent-browser`|Browser automation via Playwright — fill forms, click buttons, take screenshots, scrape pages|
|`brainstorming`|Structured pre-implementation exploration — explores requirements before touching code or making decisions|
|`check-updates`|Display the latest Claude Code change monitor report or re-run the monitor on demand|
|`content-marketing`|Read-only content tasks: backlog display, Reddit monitoring, calendar review (runs cheap on Haiku)|
|`content-marketing-draft`|Creative writing tasks: draft articles in my voice, adapt across platforms (runs on Sonnet for voice fidelity)|
|`copy-for`|Format text for a target platform (Discord, Reddit, plain text) and copy to clipboard|
|`docx`|Create, read, edit Word documents — useful for legal filings and formal business docs|
|`engage`|Scan Reddit/LinkedIn/X for engagement opportunities, score them, draft reply angles|
|`executing-plans`|Follow a plan file step by step with review checkpoints — completes the loop|
|`generate-image-openai`|Generate images via OpenAI's GPT image models — relay to MCP server|
|`good-morning`|Present the daily operational briefing and start-of-day context|
|`pdf`|PDF operations: read, merge, split, rotate, extract text — essential for legal documents|
|`pptx`|PowerPoint operations: create, edit, extract text from presentations|
|`quiz-smoke-test`|Smoke tests for a custom web app — targeted test selection based on what changed|
|`retro-deep`|Full end-of-session forensic retrospective — finds every issue, auto-applies fixes|
|`retro-quick`|Quick mid-session retrospective — scans for repeated failures and compliance gaps|
|`review-plan`|Pre-mortem review for plans and architecture decisions — stress-tests before implementation|
|`subagent-driven-development`|Fresh subagent per task with two-stage review before committing|
|`systematic-debugging`|Structured approach to diagnosing hard bugs — stops thrashing|
|`wrap-up`|End-of-session checklist: git commit, memory updates, self-improvement loop|
|`writing-plans`|Creates a structured plan file before multi-step implementation begins|
|`xlsx`|Spreadsheet operations: read, edit, create, clean messy tabular data|

The split between `content-marketing` (Haiku) and `content-marketing-draft` (Sonnet) is intentional. Displaying a backlog costs $0.001. Drafting a 1500-word article in someone's specific voice costs more and deserves a better model.

# 3. Agents (5)

Agents are specialized subagents with their own system prompts, tool access, and sometimes model assignments. They handle work that needs a dedicated context rather than cluttering the main session.

|Agent|Model|What it does|
|:-|:-|:-|
|`content-marketing`|Haiku|Read/research content tasks — backlog, monitoring, inventory|
|`content-marketing-draft`|Sonnet|Creative content work — drafting, adaptation, voice checking|
|`codex-review`|Opus|External code review via OpenAI Codex — second opinion on changes, structured findings|
|`quiz-app-tester`|Sonnet|Runs the right subset of tests (unit, E2E, accessibility, PHP) based on what changed|
|`security-reviewer`|Opus|Reviews code changes for vulnerabilities — especially important for anything touching sensitive user data|

The security reviewer exists because the web app handles personal data. That gets a dedicated review pass.

# 4. Rules Files (22)

Rules are always-on context files that load for every session. They're for domain knowledge Claude would otherwise get wrong or need to look up repeatedly.

|Rule|Domain|
|:-|:-|
|`1password.md`|How to pull secrets from 1Password CLI — credential patterns for every project|
|`bash-prohibited-commands.md`|Documents what the bash-safety-guard hook blocks, so Claude doesn't waste tool calls|
|`browser-testing.md`|Agent-browser installation fix (Playwright build quirk), testing patterns|
|`claude-cli-scripting.md`|Running `claude -p` from shell scripts — env vars to unset, prompt control flags|
|`context-handoff.md`|Protocol for saving state when context window gets heavy — handoff plan template|
|`dotfiles.md`|Config architecture, multi-machine support, naming conventions|
|`editing-claude-config.md`|How to modify hooks, agents, skills without breaking live sessions|
|`mcp-servers.md`|MCP server paths and discovery conventions|
|`proactive-research.md`|Full decision tree for when to research vs. when to ask — forces proactive lookups|
|`siteground.md`|SSH patterns and WP-CLI usage for web hosting|
|`skills.md`|Skill file conventions — structure, frontmatter requirements, testing checklist|
|`token-efficiency.md`|Context window hygiene, model selection guidance per task type|
|`wordpress-elementor.md`|Elementor stores content in `_elementor_data` postmeta, not `post_content` — the correct update flow|

The Elementor rule exists because I got burned. Spent two hours "updating" a page that never changed because Elementor completely ignores `post_content`. Now that knowledge is always in context.

# 5. Hooks (8)

Hooks are shell scripts that fire on specific Claude Code events. They're the guardrails and automation layer. Here's the core of my bash safety guard — every command runs through these regex patterns before execution:

    PATTERNS=(
      '(^|[;&|])\s*rm\b'                    # rm in command position
      '\bfind\b.*(-delete|-exec\s+rm)'       # find -delete or find -exec rm
      '^\s*>\s*/|;\s*>\s*/|\|\s*>\s*/'       # file truncation via redirect
      '\bsudo\b|\bdoas\b'                    # privilege escalation
      '\b(mkfs|dd\b.*of=|fdisk|parted|diskutil\s+erase)'  # disk ops
      '(curl|wget|fetch)\s.*\|\s*(bash|sh|zsh|source)'    # pipe-to-shell
      '(curl|wget)\s.*(-d\s*@|-F\s.*=@|--upload-file)'    # upload local files
      '>\s*.*\.env\b'                        # .env overwrite
      '\bgit\b.*\bpush\b.*(-f\b|--force-with-lease)'      # force push
    )

Each pattern has a corresponding error message. When Claude tries `rm -rf /tmp/old-stuff`, it gets: "BLOCKED: rm is not permitted. Use `mv <target> ~/.Trash/` instead."

|Hook|Event|What it does|
|:-|:-|:-|
|`bash-safety-guard.sh`|PreToolUse: Bash|Blocks `rm`, `sudo`, pipe-to-shell, force push, disk operations, file truncation, and 12 other destructive patterns|
|`clipboard-validate.sh`|PreToolUse: Bash|Validates content before clipboard operations — catches sensitive data before it leaves the terminal|
|`cloud-bootstrap.sh`|SessionStart|Installs missing system packages (like `pdftotext`) on cloud containers. No-ops on local.|
|`notify-input.sh`|Notification|macOS notification when Claude needs input and the terminal isn't in focus|
|`pdf-to-text.sh`|PreToolUse: Read|Intercepts PDF reads and runs `pdftotext` instead — converts \~50K tokens of images to \~2K tokens of text|
|`plan-review-enforcer.sh`|PostToolUse: Write/Edit|After writing a plan file, injects a mandatory review directive — pre-mortem before proceeding|
|`plan-review-gate.sh`|PreToolUse: ExitPlanMode|Content-based gate: blocks exiting plan mode if the plan file lacks review notes|
|`pre-commit-verify.sh`|PreToolUse: Bash|Advisory reminder before git commits: check tests, review diff, no debug artifacts|

The PDF hook is probably my favorite. A 33-page PDF read as images chews through \~50,000 tokens that stay in context for every subsequent API call. The hook transparently swaps it to extracted text before Claude ever sees it:

    # Redirect the Read tool to the extracted text file
    jq -n --arg path "$TMPFILE" --arg ctx "$CONTEXT" '{
        hookSpecificOutput: {
            hookEventName: "PreToolUse",
            permissionDecision: "allow",
            updatedInput: { file_path: $path },
            additionalContext: $ctx
        }
    }'

The `updatedInput` field is the key — it changes what the Read tool actually opens. Claude thinks it's reading the PDF. It's actually reading a text file. 95% smaller, no behavior change.

The plan review gate is two files working together: the enforcer injects a review step after writing, and the gate literally blocks `ExitPlanMode` if the review hasn't happened. You can't skip it.

# 6. Makefile (43 targets)

The Makefile is the workspace CLI. `make help` prints everything. Grouped by domain:

**Quiz app** (12): `quiz-dev`, `quiz-build`, `quiz-lint`, `quiz-test`, `quiz-test-all`, `quiz-db-seed`, `quiz-db-reset`, `quiz-report`, `quiz-report-send`, `quiz-validate`, `quiz-kill`, `quiz-analytics-*`

**Claude monitor** (4): `monitor-claude`, `monitor-claude-force`, `monitor-claude-report`, `monitor-claude-ack`

**Morning briefing** (5): `good-morning`, `good-morning-test`, `good-morning-weekly`, `morning-install`, `morning-uninstall`

**Workspace health** (4): `push-all`, `verify`, `status`, `setup`

**Disaster recovery** (4): `disaster-recovery`, `disaster-recovery-repos`, `disaster-recovery-mcp`, `disaster-recovery-brew`

**Infrastructure** (misc): `git-pull-install`, `inbox-install`, `refresh-claude-env`, `gym`, `claude-map`

The disaster recovery stack is something I built after a scare. `make disaster-recovery` does a full workspace restore from GitHub and 1Password: clones all repos, reinstalls MCP servers, reinstalls Homebrew packages. One command from a blank machine to fully operational.

# 7. Scheduled Jobs (2 LaunchAgents)

These run automatically in the background:

**Git auto-pull** — fast-forward pulls from origin/main every 5 minutes. The workspace is a single git repo, and I sometimes work from cloud sessions or other machines. This keeps local up to date without manual pulls.

**Inbox processor** — watches for new items dropped into an inbox file (via Syncthing from my phone or other sources) and surfaces them at session start. Part of the "Jules Den" async messaging system.

# 8. MCP Servers (1)

One custom MCP server: `openai-images`. It wraps OpenAI's image generation API and exposes it as a Claude tool. Lives in `Code/openai-images/`, symlinked into `~/.claude/mcp-servers/`. The `generate-image-openai` skill routes through it.

I deliberately kept the MCP footprint small. Every MCP server is another thing to maintain and another attack surface. One well-scoped server beats five loosely-scoped ones.

# The Part That Actually Matters

The count is impressive on paper, but the reason this setup works isn't the volume — it's the layering.

The hooks enforce behavior I'd otherwise skip under deadline pressure (plan review, safety checks). The rules load domain knowledge that would take three searches every time I need it. The skills route work to the right model at the right cost. The agents isolate context so the main session doesn't become a 100K-token mess after two hours.

Nothing here is clever for its own sake. Every piece traces back to something that broke, slowed me down, or cost money.

The most unexpected thing I learned: the personality layer (`Jules`) changes the texture of the work in ways that are hard to quantify but easy to feel. Claude Code without a persona is a tool. Claude Code with a coherent personality is closer to a collaborator. The difference matters when you're spending 6-10 hours a day in the terminal.

# What's Next in This Series

I'm writing deeper articles on each category:

* **The hooks system** — how plan-review enforcement actually works (two hooks cooperating), the bash safety guard, and why the PDF hook is worth more than its weight
* **Review cycles** — my plans get reviewed 3 times before I can execute them. The five-lens framework and how the hooks enforce it
* **The morning briefing** — `claude -p` as a background service, a 990-line orchestrator script, and the `claude -p` gotchas nobody documents
* **The personality layer** — why I named my Claude Code setup and gave it opinions. And why that makes the work better

If you want a specific deep-dive, say so in the comments.

*Running this on an M4 Macbook with a Claude Code Max subscription. Total workspace is a single git repo. If you have questions about any specific component, ask. Most of this is just config files and shell scripts, not magic.*

---

### Rank 4
**r/ClaudeCode** · score=66 · comments=29 · upvote_ratio=0.96 · age=46d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sj10ou/usage_limits_hit_me_out_of_the_blue_found_a_20k/)

**Usage limits hit me out of the blue! Found a 20K phantom token bug + cache issues. Evidence and fix inside.**

# UPDATE 2026-04-14: Version sweep + User-Agent workaround confirmed

Ran a controlled test across 4 CC versions (2.1.98, 2.1.100, 2.1.104, 2.1.107) + a UA spoof test. Used a custom Node.js proxy that decodes gzip SSE responses and extracts `cache_creation_input_tokens` from `message_start` events.

**Method:** `--print "1+1"`, same project, same machine, sequential cold-ish runs.

# Results

|Version|Payload (bytes)|cache\_creation|cache\_read|Total|Δ vs 2.1.98|
|:-|:-|:-|:-|:-|:-|
||
|v2.1.98|176,128|40,950|9,558|50,511|baseline|
|v2.1.100|174,943 (-1,185)|57,659|13,182|70,847|**+40.8%**|
|v2.1.104|178,552 (+2,424)|57,763|14,410|72,179|**+42.9%**|
|v2.1.107|180,028 (+3,900)|58,249|14,464|72,719|**+44.0%**|
|**v2.1.107 + UA=2.1.98**|**180,028 (+3,900)**|**41,095**|**10,520**|**51,618**|**+2.2%**|

# Findings

1. **UA spoof works.** v2.1.107 with `User-Agent: claude-cli/2.1.98` sends identical payload (180,028 B) but server returns 41,095 cache\_creation instead of 58,249. **17,154 fewer tokens.** The inflation is server-side, routed by User-Agent. Credit to [u/fabifont](https://www.reddit.com/user/fabifont/) on GitHub for the suggestion.
2. **The jump was v2.1.100.** \+16,709 tokens (+40.8%) in one version bump. 2.1.104 and 2.1.107 added <500 tokens each. One-time server-side injection.
3. **Payload is NOT the cause.** v2.1.100 sends *fewer* bytes than v2.1.98 but creates 16K more tokens. The \~17K extra tokens (\~65 KB of text) are injected server-side based on version string.

# Workaround (no downgrade needed)

    export ANTHROPIC_CUSTOM_HEADERS='User-Agent: claude-cli/2.1.98 (external, sdk-cli)'

Or in `settings.json` → `env` section.

Also posted on GitHub #46917 with full details.

  




**TL;DR**:

* Don't use CC versions 2.1.100/2.1.101 — they burn \~20K extra phantom tokens per request (server-side, invisible).
* **Use v2.1.98 if you can**.
* Try switching to a **fresh account and watch how /context reacts** — it may drop significantly, revealing server-side cache issues affecting your quota.

\----

I have been using Claude Code for 6 months. Before that I went through the whole path: Gemini → AI Studio → AI Studio + Claude WWW → AI Studio + Claude Desktop → Claude Desktop + AI Studio → etc... up to Claude Code + Gemini & Codex support in VS Code.

Using it pretty intensively: 3-5 separate sessions, orchestration + architect agents looking over workers. Each week 70-100% usage, never a 5h session hit. Big pressure on token efficiency: minimum overhead, audit of all files (claude.md, rules, memory files, agent memory files etc...). Hard context cap at 250k tokens — I built custom hooks that force a handoff before hitting the limit. Usually ending sessions between 180-250k.

**6th April** something changed. My sessions started to grow huge. Instead of 180-250k, I could barely finish anything under 300k... had to bypass my own prevention hooks. What was worst: every response was slow... very slow.

**8th April** doomsday: 30% of my weekly quota gone and first ever 5-hour session limit hit. That was odd...

**9th April** I decided to go on 2 subscriptions... and this was crazy. Suddenly all back to normal on the NEW login. On the $20 plan I could work much faster, smoother than on MAX $200...

**10th April** new login got corrupted too, so I started my investigation. Results are below. I hope you can join me in this, so we can gather more evidence and get this FIXED.

**Long story short:** something is very wrong with server-side cache/token management. Here's what I confirmed:

* Newer CC versions (v2.1.100+) **inject \~20K extra phantom tokens** per request, server-side. Same prompt, fewer bytes sent, more tokens billed.
* Switching accounts mid-session causes \~100K context jumps due to cache invalidation.
* The problem started server-side — no CC update in the window when my baseline jumped.

**What helped me (temporarily):**

* Pinning to v2.1.98 (details how-to below)
* **Fresh login** bought me \~**2 days of clean cache** before it degraded
* After the **new login degraded**, switching BACK to the old "corrupted" login worked fine again — the server-side cache seems to have cleared itself over time

The workarounds helped me, but what each of us gets on **Anthropic's side is a mystery**... so please share your results so we can learn more!

What I'd like from Anthropic:

* Acknowledge the server-side token injection on v2.1.100+
* Fix the cache instability that inflates context by 40-100%
* Make /context show actual billing, not unreliable estimates

\----------------------------------

**EVIDENCE (AI-assisted analysis)**

The investigation below was conducted with Claude Code itself (yes, the irony). I used an HTTP proxy to intercept raw API requests, compared multiple CC versions side-by-side, and measured actual API billing vs what the UI reports.

**Methodology**

I built a simple HTTP proxy that sits between Claude Code and api.anthropic.com. It saves the full JSON request body and headers for every API call. This lets me see exactly what CC sends — byte for byte — and compare it against what Anthropic bills.

**Test setup:**

* Same machine, same project, same settings, same prompt ("1+1")
* Multiple CC versions from local archive (v2.1.91 through v2.1.101)
* Two accounts tested (old MAX $200, new $20 plan -> 100$ later)
* Measured via --print --output-format json (gives actual usage from API response, not UI estimate)

**Finding 1: v2.1.100+ bills 20K extra tokens that aren't in the request**

https://preview.redd.it/xsa3fclxznug1.png?width=767&format=png&auto=webp&s=71f10d4f0f966d799aa965b287519c1357b7a897

The only difference in HTTP headers between versions is the \`User-Agent\` string (\`claude-cli/2.1.98\` vs \`claude-cli/2.1.100\`). Everything else — same beta flags, same SDK version, same API version, same prompt.

This means the Anthropic backend uses the User-Agent version to decide how much invisible content to inject server-side. These tokens are:

* Not in the request body
* Not visible to the user
* Billed as \`cache\_creation\_input\_tokens\`
* Present on every single API call in the session

Older versions (v2.1.91 through v2.1.98) all cluster around \~50K tokens. The jump happens at v2.1.100.

https://preview.redd.it/z80l4xwb3oug1.png?width=3475&format=png&auto=webp&s=7bf92fe4b1805f732e5e7b31816079db6dd2d434

[Version Comparision](https://preview.redd.it/x27hsfbwxnug1.png?width=3423&format=png&auto=webp&s=0d7157aea4a5aa598c9ae725feb796ae51380043)

**Finding 2: The problem started server-side, not from a CC update**

Timeline from my token logs (1,400+ API calls logged since February):

https://preview.redd.it/kbz8raj30oug1.png?width=903&format=png&auto=webp&s=9902ad3b696dc6d84de46ad971148b50a1f0c956

The baseline jumped by +30K tokens \*\*overnight on 7th April while still running v2.1.92\*\*. No CC update in that 6-hour window. This is purely server-side.

Disconnecting Asana, disabling Grove, rebooting Windows+WSL — nothing helped. The server decided to inject more tokens, and no local action could undo it.

**Finding 3: Account switching reveals cache instability**

During a live session at \~140K tokens (account #1, which built the session):

https://preview.redd.it/jo5l5ve70oug1.png?width=762&format=png&auto=webp&s=b0d53f77e98f0f5d264bca082c8505675ad9913b

Same session, same conversation, same everything — just switching which account authenticates the API calls. The context jumps by ±100K because the server-side prompt cache is keyed per account. When you switch to an account that hasn't cached your session prefix, everything gets re-counted from scratch.

**Math check: 140K (original) + 15K (work done) = 155K (after switching back). The numbers are consistent — the +100K on account #2 was pure cache overhead.**

https://preview.redd.it/3gw6s1tpxnug1.png?width=3467&format=png&auto=webp&s=83cea8ee8cbc787b9d46ff54f69482eedc6bb076

**What this means for your daily usage**

The +20K phantom tokens on v2.1.100+ compound across every request in a session:

* Each API call carries +20K overhead in the context window
* A typical session with 30-50 requests hits the context limit significantly faster
* Sessions that used to fit in 180-250K now overflow past 300K
* This directly causes faster quota exhaustion and more frequent 5-hour limit hits

The cache instability makes it worse — if the server loses your cache prefix (which seems to happen unpredictably), your session gets an additional +40-100K penalty.

**How to pin to v2.1.98**

If you have version archives available:

    ```bash
    # Check what versions you have
    ls ~/.local/share/claude/versions/
    # If v2.1.98 is there, create an alias
    alias claude-98='~/.local/share/claude/versions/2.1.98'
    # Use it instead of default claude
    claude-98
    ```

If you don't have older versions archived, you may be able to install a specific version via npm:

    ```bash npm install -g u/anthropic-ai@2.1.98

\*(Note: not all versions may be available on npm. Check what's published.)\*

**How to check your actual token billing**

Don't trust \`/context\` — it's an estimate that can be off by 40-100%. To see real billing:

    bash claude --print --no-session-persistence --output-format json "1+1" 2>/dev/null | jq '.usage'

Look at \`cache\_creation\_input\_tokens\` — that's your real baseline. If it's \~50K, you're on a clean version. If it's \~70K+, you're affected.

**Related issues**

* \[GitHub #45515\]([https://github.com/anthropics/claude-code/issues/45515](https://github.com/anthropics/claude-code/issues/45515)) — my detailed report with token logs
* \[GitHub #41788\]([https://github.com/anthropics/claude-code/issues/41788](https://github.com/anthropics/claude-code/issues/41788)) — Max 20 plan exhaustion in \~70 minutes
* Anthropic acknowledged cache/quota issues on March 26-31, 2026

\---

**Has anyone else done similar proxy analysis? I'd love to see data from other setups to confirm whether the +20K phantom is universal or account/region-specific.**

---

### Rank 5
**r/ClaudeCode** · score=66 · comments=27 · upvote_ratio=0.96 · age=95d · [permalink](https://reddit.com/r/ClaudeCode/comments/1rauafu/claude_code_2150_released_what_changed/)

**Claude Code 2.1.50 released: What changed**

**Fewer memory leaks** — This release addresses six or seven distinct memory leaks — agent task state, LSP diagnostics, completed task output, circular buffers, shell process refs — basically anything that could accumulate in long sessions was audited and fixed. Combined with new cache clearing after compaction and capped file history snapshots, this should make for more reliable long sessions.

**Better session reliability** — This got some well-deserved attention too. In previous releases, symlinked working directories could make resumed sessions invisible, and SSH disconnects could lose data. Both of these problems were fixed.

**Other wins** — Agents can declaratively run in isolated git worktrees, with new hook events for custom setup/teardown. `CLAUDE_CODE_SIMPLE` mode is now *actually* simple, stripping MCP tools, hooks, CLAUDE.md, skills, session memory, etc. And finally: Opus 4.6 fast mode gets full 1M context.

**Full changelog**

- Added support for `startupTimeout` configuration for LSP servers
- Added `WorktreeCreate` and `WorktreeRemove` hook events, enabling custom VCS setup and teardown when agent worktree isolation creates or removes worktrees.
- Fixed a bug where resumed sessions could be invisible when the working directory involved symlinks, because the session storage path was resolved at different times during startup. Also fixed session data loss on SSH disconnect by flushing session data before hooks and analytics in the graceful shutdown sequence.
- Linux: Fixed native modules not loading on systems with glibc older than 2.30 (e.g., RHEL 8)
- Fixed memory leak in agent teams where completed teammate tasks were never garbage collected from session state
- Fixed `CLAUDE_CODE_SIMPLE` to fully strip down skills, session memory, custom agents, and CLAUDE.md token counting
- Fixed `/mcp reconnect` freezing the CLI when given a server name that doesn't exist
- Fixed memory leak where completed task state objects were never removed from AppState
- Added support for `isolation: worktree` in agent definitions, allowing agents to declaratively run in isolated git worktrees.
- `CLAUDE_CODE_SIMPLE` mode now also disables MCP tools, attachments, hooks, and CLAUDE.md file loading for a fully minimal experience.
- Fixed bug where MCP tools were not discovered when tool search is enabled and a prompt is passed in as a launch argument
- Improved memory usage during long sessions by clearing internal caches after compaction
- Added `claude agents` CLI command to list all configured agents
- Improved memory usage during long sessions by clearing large tool results after they have been processed
- Fixed a memory leak where LSP diagnostic data was never cleaned up after delivery, causing unbounded memory growth in long sessions
- Fixed a memory leak where completed task output was not freed from memory, reducing memory usage in long sessions with many tasks
- Improved startup performance for headless mode (`-p` flag) by deferring Yoga WASM and UI component imports
- Fixed prompt suggestion cache regression that reduced cache hit rates
- Fixed unbounded memory growth in long sessions by capping file history snapshots
- Added `CLAUDE_CODE_DISABLE_1M_CONTEXT` environment variable to disable 1M context window support
- Opus 4.6 (fast mode) now includes the full 1M context window
- VSCode: Added `/extra-usage` command support in VS Code sessions
- Fixed memory leak where TaskOutput retained recent lines after cleanup
- Fixed memory leak in CircularBuffer where cleared items were retained in the backing array
- Fixed memory leak in shell command execution where ChildProcess and AbortController references were retained after cleanup

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=9 · comments=10 · upvote_ratio=0.59 · age=67d [media: self+attached] · [permalink](https://reddit.com/r/Anthropic/comments/1s0dr9d/claude_code_structure_that_didnt_break_after_23/)

**Claude Code structure that didn’t break after 2–3 real projects**

Been iterating on my Claude Code setup for a while. Most examples online worked… until things got slightly complex. This is the first structure that held up once I added multiple skills, MCP servers, and agents.

What actually made a difference:

* **If you’re skipping CLAUDE MD, that’s probably the issue.** I did this early on. Everything felt inconsistent. Once I defined conventions, testing rules, naming, etc, outputs got way more predictable.
* **Split skills by intent, not by “features,”** Having `code-review/`, `security-audit/`, `text-writer/` works better than dumping logic into one place. Activation becomes cleaner.
* **Didn’t use hooks at first. Big mistake.** PreToolUse + PostToolUse helped catch bad commands and messy outputs. Also useful for small automations you don’t want to think about every time.
* **MCP is where this stopped feeling like a toy.** GitHub + Postgres + filesystem access changes how you use Claude completely. It starts behaving more like a dev assistant than just prompt → output.
* **Separate agents > one “smart” agent.** Tried the single-agent approach. Didn’t scale well. Having dedicated reviewer/writer/auditor agents is more predictable.
* **Context usage matters more than I expected.** If it goes too high, quality drops. I try to stay under \~60%. Not always perfect, but a noticeable difference.
* **Don’t mix config, skills, and runtime logic.** I used to do this. Debugging was painful. Keeping things separated made everything easier to reason about.

still figuring out the cleanest way to structure agents tbh, but this setup is working well for now.

Curious how others are organizing MCP + skills once things grow beyond simple demos.

Image Credit- Brij Kishore Pandey

https://preview.redd.it/59khxqw0cjqg1.jpg?width=1280&format=pjpg&auto=webp&s=14bc8ba85e3a3ab54c55f6f3122c0f606e91e590

  


---

### Rank 2
**r/Anthropic** · score=2 · comments=1 · upvote_ratio=1.00 · age=1d · [permalink](https://reddit.com/r/Anthropic/comments/1to2yvo/building_api_monitoring_for_claude_usage_inside/)

**Building API monitoring for Claude usage inside companies, would love feedback**

I have been working on a feature for AI Stupid Level’s Smart Router that is focused on something i think more companies will need soon: proper visibility and control over internal AI API usage, especially when teams are using Claude, OpenAI, Gemini, xAI and other models through company-owned keys.

The problem i keep seeing is that companies give developers access to AI API keys, but after that they usually only see the invoice, not what each employee, team or service is actually doing with those keys.

So the new API Monitoring layer is designed around per-employee or per-team API keys, real-time spend tracking, monthly budget limits, hard blocking before a key overspends, prompt category analysis, optional prompt auditing, prompt access logs, and privacy protections like PII/secret scrubbing and encryption at rest.

The part i think is especially important is prompt visibility. If a company gives an employee a Claude API key, how do they know if it is being used for the company project, or for unrelated side projects, freelance work, personal apps, or very inefficient prompts that burn tokens unnecessarily?

Obviously this has to be handled carefully, because prompt logging can become invasive if done badly, so in our setup prompt auditing is optional, disabled by default, can be controlled per key, and is meant for company-owned API keys where the monitoring policy is clearly disclosed.

The Smart Router side also lets companies choose how requests should be routed: best overall, best for coding, best for reasoning, best for creative work, most cost-effective, or fastest response. It can also apply constraints like maximum cost per 1K tokens, maximum latency, required tool calling support, required streaming support, excluded providers, and automatic fallback if the primary model fails or becomes unavailable.

For teams using Claude heavily, I think this becomes useful because not every request needs to go to the same model, and not every API key should have unlimited spend with no audit trail.

Curious how people here think companies should handle this balance.

Should internal Anthropic API usage be monitored per employee or team, including prompt visibility when using company-owned keys, or should companies limit monitoring to spend, model usage, and token counts only?

---

### Rank 3
**r/Anthropic** · score=4 · comments=3 · upvote_ratio=1.00 · age=44d [media: self+attached] · [permalink](https://reddit.com/r/Anthropic/comments/1skz8lo/claude_code_folder_structure_reference_made_this/)

**Claude Code folder structure reference: made this after getting burned too many times**

Been using Claude Code pretty heavily for the past month, and kept getting tripped up on where things actually go. The docs cover it, but you're jumping between like 6 different pages trying to piece it together

So yeah, made a cheat sheet. covers the .claude/ directory layout, hook events, settings.json, mcp config, skill structure, context management thresholds

Stuff that actually bit me and wasted real time:

* Skills don't go in some top-level `skills/` folder. it's `.claude/skills/` , and each skill needs its own directory with an `SKILL md` inside it. obvious in hindsight
* Subagents live in `.claude/agents/` not a standalone `agents/` folder at the root
* If you're using PostToolUse hooks, the matcher needs to be `"Edit|MultiEdit|Write"` — just `"Write"` misses edits, and you'll wonder why your linter isn't running
* npm install is no longer the recommended install path. native installer is (`curl -fsSL` [`https://claude.ai/install.sh`](https://claude.ai/install.sh) `| bash`). docs updated quietly
* SessionStart and SessionEnd are real hook events. saw multiple threads saying they don't exist; they do.

Might have stuff wrong, the docs move fast. Drop corrections in comments, and I'll update it

Also, if anyone's wondering why it's an image and not a repo, fair point, might turn it into a proper MD file if people find it useful. The image was just faster to put together.

https://preview.redd.it/wtbokyeqa3vg1.jpg?width=1080&format=pjpg&auto=webp&s=a4271052464215914d92daf7dffe5f75c930c4cd



---

### Rank 4
**r/Anthropic** · score=6 · comments=2 · upvote_ratio=1.00 · age=44d · [permalink](https://reddit.com/r/Anthropic/comments/1sk79hp/what_viable_alternatives_for_projects_are/)

**What viable alternatives for Projects are actually left? (Medical / Rehabilitation use case**

  
I'm well aware of the hundreds of similar posts about the degradation and decline of Claude. However I'm hoping for some out-of-the box ideas from anyone that has one for the following use case, which is not very common in these complaint posts.

My current biggest use case of Claude is by far a "Projects" environment for my Chronic Illness (Crohn's disease and post-covid related neuroinflammation). I use it to discuss papers, topics, appointments with specialists, do reaearch on specialists etc. Also to log Post Exertional Malaise episodes, discuss sleep, HRV, my days and trends etc. Due to the immensely long waitlist currently in The Netherlands I started designing my own medication protocol to bridge these 9 months. The power of Projects is that it hallucinates less regarding my specific case, protocol, important findings etc. And due to my low energie and mental clarity makes it a lot easier to discuss stuff because the starting point contextually is usually somewhat correct.  
I use Opus in research mode to work out, or audit larger medical topics, and then implement them with either Sonnet in Projects or in CoWork if necessary. And use specific modes in Superwhisper with instructions in them to make Claude hallucinate even less on specific tasks.

The problem is (as with anyone). To take today as an example. Discussing a 2nd opinion report with a small question + the report attached as .md (about 8900 tokens), plus 2 more very short questions and replies back and forth were enough to cross 50% of my session limit. I've already slimmed down my project context files to just three. About 14000 tokens total. However the argument that these cause the "bloat" is invalid. As the 2 message after the original three that caused the 50% only added another 1% to the session usage....  
The lack of transparency is insane. But this is just unusable. And with just disability benefits I can't justify a €100 subscription just for this :(

I just can't rely just on a model's "memory". I need things to be demarcated way more. So anyone with any ideas on how to make this happen outside of Anthropic's suite: Open to ideas!!!  
Context on my knowledge level: I'm technically savvy, know my way around the terminal, claude code, etc. I watch YouTube videos on the latest AI topics for fun. Had a technical marketing - data analyst role in my last job before I got ill.

---

### Rank 5
**r/Anthropic** · score=358 · comments=261 · upvote_ratio=0.95 · age=303d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1mbo4uw/claude_code_max_new_weekly_rate_limits/)

**Claude Code Max: New Weekly Rate Limits**

(no body — link/image post)

---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=1107 · comments=118 · upvote_ratio=0.97 · age=39d [gh: 2] · [permalink](https://reddit.com/r/claude/comments/1spef7j/my_full_claude_code_setup_after_months_of_daily/)

**My full Claude Code setup after months of daily use — context discipline, MCPs, memory, subagents**

Stop blaming Claude. Your harness is the problem.

I've been running Claude Code on Opus 4.7 for 8+ hours a day on Max 5x. Zero quota issues. Here's what I actually did.

Most people complaining about Claude "going dumb" or "eating tokens" set it up like this: no memory, no tools, no rules, dump 40 files into one context window, then wonder why it hallucinates. That's not a Claude problem.

Context discipline cuts token usage roughly in half

Put a CLAUDE.md at your repo root. Stack overview, ownership matrix, hard rules — run tsc --noEmit after every edit, max 50 lines per bugfix, one fix per commit, never touch auth/Stripe/middleware without explicit approval. It loads every session. Claude stops asking the same questions.

Persistent memory lives at ~/.claude/projects/yourproject/memory/ — typed markdown files with prefixes like user_, feedback_, project_, reference_. Keep an index in MEMORY.md. You stop re-explaining your project at the start of every conversation.

Biggest single quota win: subagents for grep-work. Spawn an Explore or general-purpose agent to do the file-digging. They burn their own context, return a summary. Your main window stays clean.

Workflow discipline is where most setups fall apart

Auto-retros after every non-trivial session. Save them to docs/retros/YYYY-MM-DD-topic.md. The next session loads the latest retro automatically — continuity without re-briefing.

verification-before-completion as a hard rule. Claude cannot say "done" or "fixed" without running the verify command and showing you the output. Kills hallucinated success completely.

Atomic commits, one fix per commit, hard line limits. Clean history, easy rollback, and it forces Claude to actually scope its work.

For architecture decisions or anything involving security/migrations: one phrase triggers Claude to spawn Gemini Pro + Flash + Sonnet in parallel and synthesize. Three independent reads are better than one confident monologue.

MCP servers — let it act instead of copy-pasting

The ones I actually use:

- supabase — SQL, migrations, schemas directly from chat
- github — PRs, diffs, issues, file reads
- chrome-devtools-mcp + playwright — Claude can browse your deployed site, take screenshots, evaluate JS. It QAs itself.
- context7 — current library docs, not stale training data. Kills a specific class of hallucination entirely.
- firecrawl — on-demand scraping
- sentry — production errors read and triaged from chat
- gemini MCP — powers the multi-model consultation panel

OSS worth actually installing

graphify — takes any input (code, docs, papers, images) and produces a clustered knowledge graph as HTML + JSON. On large repos, Claude reads the graph instead of 200 files. Massive.

claude-flow — swarm orchestration, hooks, memory coordination, SPARC, TDD, code review swarms. github.com/ruvnet/claude-flow

Superpowers skills — search "superpowers skills claude code" on GitHub. The ones I use most: systematic-debugging, verification-before-completion, dispatching-parallel-agents, test-driven-development.

CodeRabbit skill reviews diffs and auto-fixes review comments. Claude Retrospective skill generates the retros mentioned above.

Hooks automate the grunt work

PreToolUse, PostToolUse, SessionStart, PreCompact, Stop. Auto-save memory, auto-run tsc on edits, sync state before compaction. Claude thinks, the harness does the janitor work.

TL:DR!

1. Write CLAUDE.md
2. Turn on persistent memory
3. Install graphify + claude-flow + 6-7 MCPs
4. Auto-retros + verification-before-completion as non-negotiables
5. Subagents for grep and file exploration
6. 50-line limit per bugfix
7. Consultation panel for hard calls

5+ hours a day, ~250 tool calls per session, atomic commits, full deploy → screenshot → verify cycles. Max 5x, no quota hit.

Claude isn't the problem. The harness is!

EDIT: https://github.com/anothervibecoder-s/claudecode-harness

I made a claude.md example based on my CLAUDE.md file, you can tell claude to fill this based on your projects! 

If it helped, just star it!

---

### Rank 2
**r/claude** · score=1171 · comments=85 · upvote_ratio=0.98 · age=61d · [permalink](https://reddit.com/r/claude/comments/1s51b5u/the_claude_code_skills_actually_worth_installing/)

**The Claude Code skills actually worth installing right now (March 2026)**

Skills launched in October 2025 and the ecosystem exploded fast. There are now thousands of them. Most are not worth your time. Here are the ones that have genuinely changed how I work.

A quick note on how skills actually work before the list: Claude scans all your installed skills at startup using only around 100 tokens per skill (just the name and description). Full instructions only load when Claude determines a skill is relevant, and those full instructions cap out under 5k tokens. This means you can have dozens installed without bloating your context on unrelated tasks.

  
**1-frontend-design**

This is the one I recommend to everyone first. Without it, ask Claude to build a landing page and you get the same result every time: Inter font, purple gradient, grid cards. The skill forces a bold design direction before a single line of code gets written. Typography choices become intentional. Color systems get built properly. Animations feel earned rather than decorative. It now has over 277,000 installs and it genuinely earns that number. The difference between output with and without this skill is not subtle.

Install: /plugin marketplace add anthropics/skills (then enable frontend-design)

  
**2-simplify**

Underrated. You use it after you already have working code. It finds everything unnecessary, flags it, and produces a cleaner version. Not just shorter, actually easier to maintain. I started running it as a final pass on almost everything.

  
**3-browser-use / agent-browser**

Lets Claude control a real browser through stable element references. Clicks, fills, screenshots, parallel sessions. Useful when there is no clean API and you need Claude to actually interact with an interface rather than just write code that would do so. Works across many agents, not just Claude Code.

  
**4-shannon (security)**

Runs real penetration tests against your staging environment. It only reports confirmed vulnerabilities with proof of concept, no false positives. The benchmark numbers on this one are unusually good. Important: only run it against systems you own or have explicit written authorization to test. This is not a passive scanner.

  
**5-test-driven-development**

Straightforward but consistently useful. Activates before implementation code gets written and enforces actual TDD discipline rather than retrofitted tests. Catches more than you expect when the tests genuinely come first.

  
**6-Composio / Connect**

If you need Claude to actually take actions across external services, Gmail, Slack, GitHub, Notion, and hundreds of others, this is the integration layer that handles OAuth and credential management so you do not have to wire it yourself.

  
**7-antigravity awesome-skills (community collection)**

Over 22,000 GitHub stars and 1,200 plus skills organized by category. The role-based bundles are worth looking at if you want a starting point rather than picking individual skills. Install one bundle, use what sticks, remove what does not.





A few honest notes after using these for a while:

Most publicly available skills hurt more than they help. One engineer tested 47 skills and found that 40 of them made output worse by adding tokens, adding latency, and narrowing what Claude would produce. Be selective.

Trigger reliability is not guaranteed. Skills activate through probabilistic pattern matching against your request, not a deterministic rule. If a skill matters for a specific task, invoke it explicitly with a slash command rather than hoping it fires automatically.

The best skill you will ever install is probably one you build yourself. Once you notice a workflow you keep re-explaining to Claude across sessions, that is exactly what a skill is for. Anthropic's Skill Creator makes building them interactive and straightforward.



What skills have you found actually worth keeping? Curious what others are running.  


---

### Rank 3
**r/claude** · score=469 · comments=79 · upvote_ratio=0.96 · age=68d · [permalink](https://reddit.com/r/claude/comments/1ryrhrh/anthropic_just_shipped_messaging_integration_for/)

**Anthropic just shipped messaging integration for Claude Code. Direct OpenClaw competitor, no dedicated hardware needed.**

Claude Code Channels launched today. The short version: you can now DM your Claude Code session from Telegram or Discord and it processes requests with full tool access. File edits, test runs, git ops, the full toolkit.

If you've been following OpenClaw, this is the same value proposition: persistent AI coding agent you can reach from your phone at 2am to push a hotfix. But you don't need a Mac Mini, Docker, or OpenClaw's 500K lines of code and 70+ dependencies. It's a --channels flag and a bot token.

The tradeoffs vs OpenClaw are real though. Channels supports 2 platforms (Telegram, Discord). OpenClaw supports 20+. Channels is Claude-only. OpenClaw runs any model (KiloClaw lets you toggle between 500+). Channels requires a paid Anthropic plan ($20-200/mo). OpenClaw is free and open source.

For most developers who just want "text my AI coder from my phone" without the setup hassle, Channels is the path of least resistance now. Power users running multi-model setups across a dozen platforms still need OpenClaw's ecosystem.

Research preview, Pro and Max subscribers can opt in. Built on MCP with Bun as the runtime.

Since the topic has some depth to it, I wrote a [longer breakdown](https://brightbean.xyz/blog/claude-code-channels-anthropic-openclaw-killer/) of the technical stack

---

### Rank 4
**r/claude** · score=319 · comments=117 · upvote_ratio=0.87 · age=87d · [permalink](https://reddit.com/r/claude/comments/1rid0do/these_dudes_are_gonna_run_once_they_see_claude/)

**These dudes are gonna run once they see Claude Code limits 💀**

I’ve been running ChatGPT and Gemini for a while and recently started using Claude too. Was I in for a shock when 5 prompts on Opus basically burned my 5-hour window. 🤣  
I didn’t even know what a “usage session” was… ChatGPT had me thinking it’s unlimited.

---

### Rank 5
**r/claude** · score=254 · comments=71 · upvote_ratio=0.89 · age=36d · [permalink](https://reddit.com/r/claude/comments/1ssa5kd/anthropic_appears_to_be_removing_its_coding_tool/)

**Anthropic appears to be removing its coding tool (Claude Code) from the $20 Pro plan for new users**

Anthropic appears to be removing its coding tool, Claude Code, from the 20 dollar Pro plan for new users, likely to control costs. Existing users may still retain access for now, but documentation and pricing suggest a shift toward higher tier plans or pay per use. The move reflects broader pressure on AI companies to rein in expensive compute usage.

It is not yet confirmed whether the change will apply retroactively to all Pro users. About 2 percent of new Pro account users had this, at least temporarily. Not sure if this also applies to Cowork.

I can somewhat understand turning off access for third party tools like OpenClaw, but this is a direct enshittification of their customers. To be clear, this has been spotted in the wild in 2 percent of signups. I generally never complain about Claude, but this is different. I found this story on Techmeme.

 https://www.wheresyoured.at/news-anthropic-removes-pro-cc/

---
