# Layer-4 Validation — Tupel 3: "claude code LSP"

Query: `claude code LSP`
Expected Gold-Post: `1rh5pcm` in r/ClaudeCode ([permalink](https://reddit.com/r/ClaudeCode/comments/1rh5pcm/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeCode)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeAI** · score=1332 · comments=135 · upvote_ratio=0.95 · age=102d · [permalink](https://reddit.com/r/ClaudeAI/comments/1r4tk3u/there_are_28_official_claude_code_plugins_most/)

**There are 28 official Claude Code plugins most people don't know about. Here's what each one does and which are worth installing.**

**TLDR:** Claude Code has 50+ official plugins in `~/.claude/plugins/`. Most impactful: typescript-lsp, security-guidance, context7, playwright. Browse the full list in the directory and install what fits your workflow.  
  
I was poking around my Claude Code config the other day and stumbled on something I hadn't seen anyone talk about: there's an official plugin marketplace sitting at `~/.claude/plugins/marketplaces/claude-plugins-official/plugins/` with 50+ plugins in it.

Most of these aren't surfaced anywhere obvious in the docs. I went through all of them, installed several, and figured I'd share what I found since this sub seems like the right place for it.

**Where to find them**

The plugin directory lives at:

    ~/.claude/plugins/marketplaces/claude-plugins-official/plugins/

Each plugin is a folder with its own config. You can browse what's available and install from there.

**The full list, categorized**

I split these into two buckets: technical (for developers) and non-technical (for workflow/style/project management).

**Technical plugins:**

* **typescript-lsp** \-- Adds TypeScript language server integration. Claude gets real type checking, go-to-definition, and error diagnostics instead of guessing. If you write TypeScript this is probably the single most impactful plugin.
* **playwright** \-- Browser automation and testing. Claude can launch a browser, navigate pages, take screenshots, fill forms, run end-to-end tests. Useful if you're building anything with a frontend.
* **security-guidance** \-- Scans for common vulnerabilities. Catches things like hardcoded secrets, auth bypass patterns, and injection risks. Runs passively as Claude writes code.
* **code-review** \-- Structured code review with quality scoring. Gives Claude a framework for reviewing PRs rather than just saying "looks good."
* **pr-review-toolkit** \-- Similar to code-review but focused on the PR workflow specifically. Generates review comments, suggests changes, checks for common PR issues.
* **commit-commands** \-- Standardizes commit messages. If you care about conventional commits or consistent git history, this helps.
* **code-simplifier** \-- Identifies overly complex code and suggests simplifications. Measures cyclomatic complexity and flags functions that are doing too much.
* **context7** \-- Documentation lookup. Claude can fetch up-to-date docs for libraries instead of relying on training data. Useful when you're working with fast-moving frameworks.

**Non-technical plugins:**

* **claude-md-management** \-- Auto-maintains your [CLAUDE.md](http://CLAUDE.md) project file. Keeps it structured, updates sections, prevents it from becoming a mess over time.
* **explanatory-output-style** \-- Changes Claude's output style to be more educational. It explains the "why" behind decisions, not just the "what." Useful if you're learning or want better documentation in conversations.
* **learning-output-style** \-- Similar to explanatory but specifically geared toward teaching. Claude breaks things down more gradually and checks understanding.
* **frontend-design** \-- UI/UX design patterns and guidance. Claude references established design systems and accessibility standards when building frontend components.
* **claude-code-setup** \-- Project scaffolding. Helps set up new projects with proper structure, configs, and boilerplate.
* **feature-dev** \-- Feature development workflow. Structures how Claude approaches building a new feature: requirements, design, implementation, testing.

There are about 13+ more that I haven't listed because they're either very niche or I haven't tested them enough to have an opinion. You can browse the full directory yourself.

**Which ones I actually recommend (high impact)**

After installing and testing several of these, here's my tier list:

1. **typescript-lsp** \-- The difference in code quality is noticeable. Claude stops guessing at types and actually checks them.
2. **security-guidance** \-- Caught a real auth bypass in my codebase that Claude had originally written and never flagged. Worth it for that alone.
3. **context7** \-- No more outdated API suggestions. It actually looks up current docs.
4. **playwright** \-- If you have any frontend, being able to run real browser tests through Claude is a significant upgrade.

**Worth trying (depends on your workflow):**

5. **code-review** \-- Good if you're a solo dev and want a second pair of eyes.  
6. **claude-md-management** \-- Good if your [CLAUDE.md](http://CLAUDE.md) keeps getting messy.  
7. **explanatory-output-style** \-- Good if you want to understand the code Claude writes, not just use it.  
8. **frontend-design** \-- Good if you're building UI and want better defaults.

**The bigger picture**

My rough estimate is that Claude Code at default settings is running at maybe 60% of what it can actually do. These plugins aren't just cosmetic -- typescript-lsp gives it real type awareness, security-guidance catches vulnerabilities passively, and context7 means it's working with current documentation instead of whatever was in its training data.

The surprising thing to me was how many of these exist and how little they're discussed. I've been using Claude Code daily for months and only found these by accident.

Has anyone else been using these plugins? Curious which ones other people have found useful?

  
**EDIT:** Thanks for the feedback (and the roasting). Some corrections based on the comments:

* The actual plugin count is **53**, not 27. i only listed the ones i had tested or had opinions on, but should have stated the full count upfront. my bad.
* Several of these ARE in the docs if you know where to look. "hadn't seen anyone talk about" was my experience, not a statement about discoverability for everyone. Poor framing on my part.
* Fixed the hookify description in an earlier edit (it's for Claude Code hooks, not React hooks). Thanks u/KnifeFed for catching that.
* For anyone wanting the complete list, just run `ls ~/.claude/plugins/marketplaces/claude-plugins-official/plugins/` and browse yourself. Better than taking my word for it.

Appreciate the corrections.

---

### Rank 2
**r/ClaudeAI** · score=523 · comments=129 · upvote_ratio=0.98 · age=140d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1q6q9my/claudecode_v210_just_dropped/)

**Claude-Code v2.1.0 just dropped**

Huuuge list of changes. Biggest update yet?

> https://github.com/anthropics/claude-code/commit/870624fc1581a70590e382f263e2972b3f1e56f5

## 2.1.0 (2026-01-07)

- Added automatic skill hot-reload - skills created or modified in `~/.claude/skills` or `.claude/skills` are now immediately available without restarting the session
- Added support for running skills and slash commands in a forked sub-agent context using `context: fork` in skill frontmatter
- Added support for `agent` field in skills to specify agent type for execution
- Added `language` setting to configure Claude's response language (e.g., language: "japanese")
- Changed Shift+Enter to work out of the box in iTerm2, WezTerm, Ghostty, and Kitty without modifying terminal configs
- Added `respectGitignore` support in `settings.json` for per-project control over @-mention file picker behavior
- Added `CLAUDE_CODE_HIDE_ACCOUNT_INFO` environment variable to hide email and organization from the UI, useful for streaming or recording sessions
- Fixed security issue where sensitive data (OAuth tokens, API keys, passwords) could be exposed in debug logs
- Fixed files and skills not being properly discovered when resuming sessions with `-c` or `--resume`
- Fixed pasted content being lost when replaying prompts from history using up arrow or Ctrl+R search
- Fixed Esc key with queued prompts to only move them to input without canceling the running task
- Reduced permission prompts for complex bash commands
- Fixed command search to prioritize exact and prefix matches on command names over fuzzy matches in descriptions
- Fixed PreToolUse hooks to allow `updatedInput` when returning `ask` permission decision, enabling hooks to act as middleware while still requesting user consent
- Fixed plugin path resolution for file-based marketplace sources
- Fixed LSP tool being incorrectly enabled when no LSP servers were configured
- Fixed background tasks failing with "git repository not found" error for repositories with dots in their names
- Fixed Claude in Chrome support for WSL environments
- Fixed Windows native installer silently failing when executable creation fails
- Improved CLI help output to display options and subcommands in alphabetical order for easier navigation
- Added wildcard pattern matching for Bash tool permissions using `*` at any position in rules (e.g., `Bash(npm *)`, `Bash(* install)`, `Bash(git * main)`)
- Added unified Ctrl+B backgrounding for both bash commands and agents - pressing Ctrl+B now backgrounds all running foreground tasks simultaneously
- Added support for MCP `list_changed` notifications, allowing MCP servers to dynamically update their available tools, prompts, and resources without requiring reconnection
- Added `/teleport` and `/remote-env` slash commands for claude.ai subscribers, allowing them to resume and configure remote sessions
- Added support for disabling specific agents using `Task(AgentName)` syntax in settings.json permissions or the `--disallowedTools` CLI flag
- Added hooks support to agent frontmatter, allowing agents to define PreToolUse, PostToolUse, and Stop hooks scoped to the agent's lifecycle
- Added hooks support for skill and slash command frontmatter
- Added new Vim motions: `;` and `,` to repeat f/F/t/T motions, `y` operator for yank with `yy`/`Y`, `p`/`P` for paste, text objects (`iw`, `aw`, `iW`, `aW`, `i"`, `a"`, `i'`, `a'`, `i(`, `a(`, `i[`, `a[`, `i{`, `a{`), `>>` and `<<` for indent/dedent, and `J` to join lines
- Added `/plan` command shortcut to enable plan mode directly from the prompt
- Added slash command autocomplete support when `/` appears anywhere in input, not just at the beginning
- Added `--tools` flag support in interactive mode to restrict which built-in tools Claude can use during interactive sessions
- Added `CLAUDE_CODE_FILE_READ_MAX_OUTPUT_TOKENS` environment variable to override the default file read token limit
- Added support for `once: true` config for hooks
- Added support for YAML-style lists in frontmatter `allowed-tools` field for cleaner skill declarations
- Added support for prompt and agent hook types from plugins (previously only command hooks were supported)
- Added Cmd+V support for image paste in iTerm2 (maps to Ctrl+V)
- Added left/right arrow key navigation for cycling through tabs in dialogs
- Added real-time thinking block display in Ctrl+O transcript mode
- Added filepath to full output in background bash task details dialog
- Added Skills as a separate category in the context visualization
- Fixed OAuth token refresh not triggering when server reports token expired but local expiration check disagrees
- Fixed session persistence getting stuck after transient server errors by recovering from 409 conflicts when the entry was actually stored
- Fixed session resume failures caused by orphaned tool results during concurrent tool execution
- Fixed a race condition where stale OAuth tokens could be read from the keychain cache during concurrent token refresh attempts
- Fixed AWS Bedrock subagents not inheriting EU/APAC cross-region inference model configuration, causing 403 errors when IAM permissions are scoped to specific regions
- Fixed API context overflow when background tasks produce large output by truncating to 30K chars with file path reference
- Fixed a hang when reading FIFO files by skipping symlink resolution for special file types
- Fixed terminal keyboard mode not being reset on exit in Ghostty, iTerm2, Kitty, and WezTerm
- Fixed Alt+B and Alt+F (word navigation) not working in iTerm2, Ghostty, Kitty, and WezTerm
- Fixed `${CLAUDE_PLUGIN_ROOT}` not being substituted in plugin `allowed-tools` frontmatter, which caused tools to incorrectly require approval
- Fixed files created by the Write tool using hardcoded 0o600 permissions instead of respecting the system umask
- Fixed commands with `$()` command substitution failing with parse errors
- Fixed multi-line bash commands with backslash continuations being incorrectly split and flagged for permissions
- Fixed bash command prefix extraction to correctly identify subcommands after global options (e.g., `git -C /path log` now correctly matches `Bash(git log:*)` rules)
- Fixed slash commands passed as CLI arguments (e.g., `claude /context`) not being executed properly
- Fixed pressing Enter after Tab-completing a slash command selecting a different command instead of submitting the completed one
- Fixed slash command argument hint flickering and inconsistent display when typing commands with arguments
- Fixed Claude sometimes redundantly invoking the Skill tool when running slash commands directly
- Fixed skill token estimates in `/context` to accurately reflect frontmatter-only loading
- Fixed subagents sometimes not inheriting the parent's model by default
- Fixed model picker showing incorrect selection for Bedrock/Vertex users using `--model haiku`
- Fixed duplicate Bash commands appearing in permission request option labels
- Fixed noisy output when background tasks complete - now shows clean completion message instead of raw output
- Fixed background task completion notifications to appear proactively with bullet point
- Fixed forked slash commands showing "AbortError" instead of "Interrupted" message when cancelled
- Fixed cursor disappearing after dismissing permission dialogs
- Fixed `/hooks` menu selecting wrong hook type when scrolling to a different option
- Fixed images in queued prompts showing as "[object Object]" when pressing Esc to cancel
- Fixed images being silently dropped when queueing messages while backgrounding a task
- Fixed large pasted images failing with "Image was too large" error
- Fixed extra blank lines in multiline prompts containing CJK characters (Japanese, Chinese, Korean)
- Fixed ultrathink keyword highlighting being applied to wrong characters when user prompt text wraps to multiple lines
- Fixed collapsed "Reading X files…" indicator incorrectly switching to past tense when thinking blocks appear mid-stream
- Fixed Bash read commands (like `ls` and `cat`) not being counted in collapsed read/search groups, causing groups to incorrectly show "Read 0 files"
- Fixed spinner token counter to properly accumulate tokens from subagents during execution
- Fixed memory leak in git diff parsing where sliced strings retained large parent strings
- Fixed race condition where LSP tool could return "no server available" during startup
- Fixed feedback submission hanging indefinitely when network requests timeout
- Fixed search mode in plugin discovery and log selector views exiting when pressing up arrow
- Fixed hook success message showing trailing colon when hook has no output
- Multiple optimizations to improve startup performance
- Improved terminal rendering performance when using native installer or Bun, especially for text with emoji, ANSI codes, and Unicode characters
- Improved performance when reading Jupyter notebooks with many cells
- Improved reliability for piped input like `cat refactor.md | claude`
- Improved reliability for AskQuestion tool
- Improved sed in-place edit commands to render as file edits with diff preview
- Improved Claude to automatically continue when response is cut off due to output token limit, instead of showing an error message
- Improved compaction reliability
- Improved subagents (Task tool) to continue working after permission denial, allowing them to try alternative approaches
- Improved skills to show progress while executing, displaying tool uses as they happen
- Improved skills from `/skills/` directories to be visible in the slash command menu by default (opt-out with `user-invocable: false` in frontmatter)
- Improved skill suggestions to prioritize recently and frequently used skills
- Improved spinner feedback when waiting for the first response token
- Improved token count display in spinner to include tokens from background agents
- Improved incremental output for async agents to give the main thread more control and visibility
- Improved permission prompt UX with Tab hint moved to footer, cleaner Yes/No input labels with contextual placeholders
- Improved the Claude in Chrome notification with shortened help text and persistent display until dismissed
- Improved macOS screenshot paste reliability with TIFF format support
- Improved `/stats` output
- Updated Atlassian MCP integration to use a more reliable default configuration (streamable HTTP)
- Changed "Interrupted" message color from red to grey for a less alarming appearance
- Removed permission prompt when entering plan mode - users can now enter plan mode without approval
- Removed underline styling from image reference links
- [SDK] Changed minimum zod peer dependency to ^4.0.0
- [VSCode] Added currently selected model name to the context menu
- [VSCode] Added descriptive labels on auto-accept permission button (e.g., "Yes, allow npm for this project" instead of "Yes, and don't ask again")
- [VSCode] Fixed paragraph breaks not rendering in markdown content
- [VSCode] Fixed scrolling in the extension inadvertently scrolling the parent iframe
- [Windows] Fixed issue with improper rendering

---

### Rank 3
**r/ClaudeAI** · score=657 · comments=83 · upvote_ratio=0.96 · age=118d [gh: 4] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1qquxle/the_complete_guide_to_claude_code_v4_the/)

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

### Rank 4
**r/ClaudeAI** · score=329 · comments=66 · upvote_ratio=0.83 · age=34d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1strcoa/claude_code_has_big_problems_and_the_postmortem/)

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

### Rank 5
**r/ClaudeAI** · score=297 · comments=112 · upvote_ratio=0.79 · age=153d · [permalink](https://reddit.com/r/ClaudeAI/comments/1pvcjfr/claude_code_now_has_a_new_helper_called_lsp_smart/)

**Claude Code now has a new helper called LSP - Smart reading glasses for your code**

Claude Code now has a new helper called LSP (think of it like having really smart reading glasses for your code).

# What does it do?

Before: Claude Code would look through ALL your files one by one to find stuff - like looking through every book in a library.

Now: Claude Code can jump straight to the exact spot - like having a magic map that shows exactly where everything is!

# How to turn it on:

1. Type `/plugin`
2. Find your coding language (like Python, JavaScript, etc.)
3. Click install
4. That's it!

# Why is this awesome?

* **Finds stuff FAST** \- Instead of searching everywhere, it knows exactly where things are
* **Less mistakes** \- It understands your code better, so it makes fewer errors
* **Works like a pro** \- Professional coders use these tools, and now Claude Code does too!

# Example:

You can ask: "Find everywhere this function is used" and it will show you ALL the places instantly, instead of guessing.

It's like the difference between:

* Asking a librarian where a book is ✅
* Looking through every shelf yourself ❌

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeCode** · score=888 · comments=171 · upvote_ratio=0.99 · age=88d [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1rh5pcm/enable_lsp_in_claude_code_code_navigation_goes/)

**Enable LSP in Claude Code: code navigation goes from 30-60s to 50ms with exact results**

https://preview.redd.it/9v9tasxyd9mg1.png?width=1282&format=png&auto=webp&s=6bad4e96397f4f7c226fe0448978be4e6872d59f

If you've noticed Claude Code taking 30-60 seconds to find a function, or returning the wrong file because it matched a comment instead of the actual definition, it's because it uses text-based grep by default. It doesn't understand your code's structure at all.

There's a way to fix this using LSP (Language Server Protocol). LSP is the same technology that makes VS Code "smart" when you ctrl+click a function and it jumps straight to the definition. It's a background process that indexes your code and understands types, definitions, references, and call chains.

Claude Code can connect to these same language servers. The setup has three parts: a hidden flag in settings.json (`ENABLE_LSP_TOOL`), installing a language server for your stack (pyright for Python, gopls for Go, etc.), and enabling a Claude Code plugin. About 2 minutes total.

After setup:

* "Where is authenticate defined?" returns the exact location in \~50ms instead of scanning hundreds of files
* "What calls processPayment?" traces the actual call hierarchy
* After every edit, the language server checks for type errors automatically

That last one is a big deal. When Claude changes a function signature and breaks a caller somewhere else, the diagnostics catch it immediately instead of you finding it 10 prompts later.

Two things that tripped me up: Claude Code has a plugin system most people don't know about, and plugins can be installed but silently disabled. Both covered in the writeup.

Full guide with setup for 11 languages, the plugin architecture, debug logs, and a troubleshooting table: [https://karanbansal.in/blog/claude-code-lsp/](https://karanbansal.in/blog/claude-code-lsp/)

What's everyone's experience been? Curious if there are other hidden flags worth knowing about

---

### Rank 2
**r/ClaudeCode** · score=401 · comments=192 · upvote_ratio=0.90 · age=56d [media: image] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sa6y2w/this_is_how_i_10x_code_quality_and_security_with/)

**This Is How I 10x Code Quality and Security With Claude Code and Opus 4.6**

Some people have problems with Claude Code and Opus and say it makes a lot of mistakes.  

In my experience that's true - the less Opus thinks, the more it hallucinates and makes mistakes.

But, the more Opus thinks, the more he catches his mistakes as well as adjacent mistakes that you might not have noticed before (ie. latent bugs).

So, the thing I've found that helps incredibly with improving the quality of work CC does, is I have Claude spin out agents to both review my plans, and then I spin them out to review the code, after implementation.

In the attached screenshot, I was working on refining my current workflow and context/agent  files and I wanted to make extra sure that I didn't miss anything - so I sent most of my team out in pairs to review it.   

The beauty is they all get clean context, review separately and then come back and can talk amongst themselves/reach consensus.

Anyway, I'm posting this to help people realize that you can tell Claude Code to spin out agents to review anything at anytime, including plans, code, settings, context files, workflows, etc.

If you have questions or anything, please let me know.

I only use Opus 4.6 with max effort on and i have my agents set to use max effort as well.  I'm a 2x Max 20x user - and I go through the weekly limits of one 20x plan in about 3-4 days.

---

### Rank 3
**r/ClaudeCode** · score=119 · comments=52 · upvote_ratio=0.91 · age=71d [gh: 1] [media: video] · [permalink](https://reddit.com/r/ClaudeCode/comments/1rwsiyf/i_use_claude_code_to_research_reddit_before/)

**I use Claude Code to research Reddit before writing code — here's the MCP server I built for it (470 stars)**

Some of you know me from the [LSP](https://karanbansal.in/blog/claude-code-lsp/) and [Hooks](https://karanbansal.in/blog/claude-code-hooks/) posts. I also built reddit-mcp-buddy — a Reddit MCP server that just crossed 470 stars and 76K downloads. Wanted to share how I actually use it with Claude Code, since most demos only show Claude Desktop.

**Add it in one command:**
```bash
claude mcp add --transport stdio reddit-mcp-buddy -s user -- npx -y reddit-mcp-buddy
```

**How I actually use it:**

1. **Before picking a library** — "Search r/node and r/webdev for people who used Drizzle ORM for 6+ months. What breaks at scale?" Saves me from choosing something I'll regret in 3 months.

2. **Debugging the weird stuff** — "Search Reddit for 'ECONNRESET after upgrading to Node 22'" — finds the one thread where someone actually solved it. Faster than Stack Overflow for anything recent.

3. **Before building a feature** — "What are the top complaints about [competing product] on r/SaaS?" Claude summarizes 30 threads in 10 seconds instead of me scrolling for an hour.

4. **Staying current without context-switching** — "What's trending on r/ClaudeCode this week? Anything relevant to MCP servers?" while I'm heads-down coding.

**Why this over a browser MCP or web search:**
- Structured data — Claude gets clean posts, comments, scores, timestamps. Not scraped HTML.
- Cached — repeated queries don't burn API calls.
- 5 focused tools instead of "here's a browser, figure it out."
- Up to 100 req/min with auth. No setup needed for basic usage.

Works with any MCP client but Claude Code is where I use it most.

GitHub: https://github.com/karanb192/reddit-mcp-buddy

---

### Rank 4
**r/ClaudeCode** · score=107 · comments=42 · upvote_ratio=0.89 · age=63d [gh: 5] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1s3xjn4/i_measured_claude_codes_hidden_token_overhead/)

**I measured Claude Code's hidden token overhead — here's what's actually eating your context (v2.1.84, with methodology)**

**EDIT 2:** Based on comments, I ran two more experiments to try to reproduce the rapid quota burn people are reporting. Still haven't caught the virus.

**Test 1 (simple coding):** 4 turns of writing/refactoring a Python script on `claude-opus-4-6[1m]`. Context: 16k to 25k. Usage bar: stayed at 3%. Didn't move.

**Test 2 (forced heavy thinking):** 4 turns of ULTRATHINK prompts on `opus[1m]` with high reasoning effort (distributed systems architecture, conflicting requirements, self-critique). Context grew faster: 16k to 36k. Messages bucket hit 24.4k tokens. But the usage bar? Still flat at 4%.

                         Simple coding          ULTRATHINK (heavy reasoning)
    Context growth:      16k -> 25k             16k -> 36k
    Messages bucket:     60 -> 10k tokens       60 -> 24.4k tokens
    /usage (5h):         3% -> 3%               4% -> 4%
    /usage (7d):         11% -> 11%             11% -> 11%

Both tests ran on opus\[1m\], off-peak hours (caveat: Anthropic has doubled off-peak limits recently, so morning users with peak-hour rates might see different numbers).

I will say, I DID experience faster quota drain last week when I had more plugins active and was running Agent Teams/swarms. Turned off a bunch of plugins since then and haven't had the issue. Could be coincidence, could be related.

If you're getting hit hard, I'd genuinely love to see your `/usage` and `/context` output. Even just the numbers after a turn or two. If we can compare configs between people who are burning fast and people who aren't, that might actually isolate what's different.

**EDIT:** Several comments are pointing out (correctly) that 16K of startup overhead alone doesn't explain why Max plan users are burning through their 5-hour quota in 1-2 messages. I agree. I'm running a per-turn trace right now (tracking /usage and /context) after each turn in a live session to see how the quota actually drains. Early results: 4 turns of coding barely moved the 5h bar (stayed at 3%). So the "burns in 1-2 messages" experience might be specific to certain workflows, the 1M context variant, or heavy MCP/tool usage. Will update with full per-turn data when the trace finishes.

**UPDATE: Per-turn trace results (opus\[1m\])**

So I'll be honest, I might just be one of the lucky survivors who hasn't caught the context-rot virus yet. I ran a 4-turn coding session on `claude-opus-4-6[1m]` (confirmed 1M context) and my quota barely moved:

    Turn          /usage (5h)   /usage (7d)   /context         Messages bucket
    ─────────────────────────────────────────────────────────────────────────
    Startup       3%            11%           16k/1000k (2%)   60 tokens
    After turn 1  3%            11%           18k/1000k (2%)   3.1k tokens
    After turn 2  3%            11%           20k/1000k (2%)   5.2k tokens
    After turn 3  3%            11%           23k/1000k (2%)   7.5k tokens
    After turn 4  3%            11%           25k/1000k (3%)   10k tokens

Context grew linearly as expected (\~2-3k per turn). Usage bar didn't move at all across 4 turns of writing and refactoring a Python script.

In case it helps anyone compare, here's my setup:

    Version:  2.1.84
    Model:    claude-opus-4-6[1m]
    Plan:     Max
    
    Plugins (2 active, 7 disabled):
      Active:   claude-md-management, hookify
      Disabled: agent-sdk-dev, claude-hud, superpowers, github,
                plugin-dev, skill-creator, code-review
    
    MCP Servers: 2 (tmux-comm, tmux-comm-channel)
      NOT running: Chrome MCP, Context7, or any large third-party MCP servers
    
    CLAUDE.md: ~13KB (project) + ~1KB (parent)
    Hooks: 1 UserPromptSubmit hook
    Skills: 1 user skill loaded
    Extra usage: not enabled

I know a bunch of you are getting wrecked on usage and I'm not trying to dismiss that. I just couldn't reproduce it with this config. If you're burning through fast, maybe try comparing your plugin/MCP setup to this. The disabled plugins and absence of heavy MCP servers like Context7 or Chrome might be the difference.

One small inconsistency I did catch: the status bar showed `7d:10%` while the `/usage` dialog showed `11%`. Minor, but it means the two displays aren't perfectly in sync.

# TL;DR

Before you type a single word, Claude Code v2.1.84 eats **16,063 tokens** of hidden overhead in an empty directory, and **23,000 tokens** in a real project. Built-in tools alone account for \~10,000 tokens. Your usage "fills up faster" because the startup prompt grew, not because the context window shrunk.

# Why I Did This

I kept seeing the same posts. Context filling up faster. Usage bars jumping to 50% after one message. People saying Anthropic quietly reduced the context window. Nobody was actually measuring anything. So I did.

**Setup:**

* Claude Code v2.1.84
* Model: claude-opus-4-6\[1m\]
* macOS, /opt/homebrew/bin/claude
* Method: `claude -p --output-format json --no-session-persistence 'hello'`

# Results

https://preview.redd.it/0b649qqu1crg1.png?width=2000&format=png&auto=webp&s=d54e75fb102d51724966be07289b0830f053099a

|Scenario|Hidden Tokens (before your first word)|Notes|
|:-|:-|:-|
|Empty directory, default|**16,063**|Tools, skills, plugins, MCP all loaded|
|Empty directory, `--tools=''`|**5,891**|Disabling tools saved \~10,000 tokens|
|Real project, default|**23,000**|Project instructions, hooks, MCP servers add \~7,000 more|
|Real project, stripped|**12,103**|Even with tools+MCP disabled, project config adds \~6,200 tokens|

# What's Eating Your Tokens

Debug logs on a fresh session in an empty directory:

* **12 plugins** loaded
* **14 skills** attached
* **45 official MCP URLs** catalogued
* **4 hooks** registered
* Dynamic tool loading initialized

In a real project, add your CLAUDE.md files, .mcp.json configs, AGENTS.md, hooks, memory files, and settings on top of that.

Your "hello" shows up with 16-23K tokens of entourage already in the room.

# Context and Usage Are Different Things

A lot of people are conflating two separate systems:

1. **Context limit** = how much fits in the conversation window (still 1M for Max+Opus)
2. **Usage limit** = your 5-hour / 7-day API quota

They feel identical when you hit them. They are not. Anthropic fixed bugs in v2.1.76 and v2.1.78 where one was showing up as the other, but the confusion is still everywhere.

**GitHub issues that confirm real bugs here:**

* [\#28927](https://github.com/anthropics/claude-code/issues/28927): 1M context started consuming extra usage after auto-update
* [\#29330](https://github.com/anthropics/claude-code/issues/29330): opus\[1m\] hit rate limits while standard 200K worked fine
* [\#36951](https://github.com/anthropics/claude-code/issues/36951): UI showed near-zero usage, backend said extra usage required
* [\#39117](https://github.com/anthropics/claude-code/issues/39117): Context accounting mismatch between UI and /context

# What You Can Do Right Now

1. `--bare` skips plugins, hooks, LSP, memory, MCP. As lean as it gets.
2. `--tools=''` saves \~10,000 tokens right away.
3. `--strict-mcp-config` ignores external MCP configs.
4. **Keep CLAUDE.md small.** Every byte gets injected into every prompt.
5. **Know what you're looking at.** `/context` shows context window state. The status bar shows your quota. Different systems, different numbers.

# What Actually Happened

The March 2026 "fills up faster" experience is real. But it's not a simple context window reduction.

1. **The startup prompt got heavier.** More tools, skills, plugins, hooks, MCP.
2. **The 1M context rollout and extra-usage policies created quota confusion.**
3. **There were real bugs** in context accounting and compaction, mostly fixed in v2.1.76 through v2.1.84.

Anthropic didn't secretly shrink your context window. The window got loaded with more overhead, and the quota system got confusing. They're working on both. The one thing that would help the most is a token breakdown at startup so you can actually see what's eating your budget before you start working.

# Methodology

All measurements:

    claude -p --output-format json --no-session-persistence 'hello'

Token counts from API response metadata (`cache_creation_input_tokens` \+ `cache_read_input_tokens`). Debug logs via `--debug`. Release notes from the [official changelog](https://github.com/anthropics/claude-code/releases).

v2.1.84 added `--bare` mode, capped MCP tool descriptions at 2KB, and improved rate-limit warnings. They know about this and they're fixing it.

---

### Rank 5
**r/ClaudeCode** · score=1 · comments=31 · upvote_ratio=0.67 · age=22d · [permalink](https://reddit.com/r/ClaudeCode/comments/1t4qs31/i_indexed_33k_claude_code_plugins_from_github/)

**I indexed 33K Claude Code plugins from GitHub**

I’ve been building a search engine for Claude Code plugins, and after indexing \~33K GitHub repos/components, I figured I’d share some of what I found.

The short version: the ecosystem is much more active than I expected, but discovery is still pretty painful.

Some numbers:

* 32,933 plugins indexed
* Growing by roughly 280/day right now
* 8,381 added in the last 30 days
* 175K skills, 63K commands, and 51K agents indexed
* MCP servers, hooks, LSP servers, output styles, themes, and monitors make up the rest
* Among plugins with a known last commit date, 17.9% are stale, meaning no commit in the last 90 days
* 50.4% have zero stars
* 75% have fewer than 5 stars
* Only \~7% have both 5+ stars and a commit in the last 30 days
* That works out to about 2,260 plugins out of \~33K
* 14,062 distinct authors
* Median author has 1 plugin
* The most prolific author has 386

The thing that surprised me most is that abandonment was not the main issue. At least among plugins where commit data is available, most are not stale by commit recency.

The bigger problem is that there are thousands of active plugins, but GitHub search is not a great way to figure out which ones are actually worth your attention.

That’s why I built ClaudePluginHub: [https://claudepluginhub.com](https://claudepluginhub.com)

It indexes GitHub manifests every few hours and lets you search across the actual components inside repos: slash commands, skills, hooks, MCP servers, agents, themes, etc. It also shows stars, commit recency, and maintainer activity.

Free to use, no approval gate.

Disclosure: I built this solo. It’s an independent directory and is not affiliated with Anthropic. The directory itself is free. There is also a “Plugin Recommender” tool that analyzes your repo and recommends plugins for your stack. Free users get limited weekly usage; the paid plan raises the limits.

I also just shipped ownership verification via GitHub OAuth. Only 4 plugins have been claimed so far, so if you maintain a Claude Code plugin and want to claim/manage your listing, I’d genuinely like early feedback.

Question for people here: when you’re choosing between 5 plugins that all do roughly the same thing, what signal actually makes the decision for you?

Stars feel pretty weak. Recency helps, but it’s not enough. I’m still tuning ranking and would like to know what signals people actually trust.

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=1 · comments=0 · upvote_ratio=1.00 · age=42d [media: link: reddit.com] · [permalink](https://reddit.com/r/Anthropic/comments/1smvc0u/the_bridge_gives_claude_keys_to_lsp_deep_inside/)

**The Bridge gives Claude keys to LSP deep inside the CLI & Editor, writing code from anywhere (Works locally, over SSH, in Docker, and on a VPS)**

(no body — link/image post)

---

### Rank 2
**r/Anthropic** · score=0 · comments=7 · upvote_ratio=0.33 · age=14d [gh: 1] · [permalink](https://reddit.com/r/Anthropic/comments/1tc7y1e/i_was_trying_to_build_persistent_memory_but_ended/)

**I was trying to build persistent memory but ended up with this!**

I was building this tool called GrapeRoot. I was using Claude Code heavily, and the main idea was to make the LLM aware about my codebase once so it could learn it and not re-read the codebase again and again. But when I learnt that this is not how LLMs work and how Claude Code actually handles context, I was 100 percent sure there had to be some method to optimize this. Because honestly, I can’t pay $200/month just to re-read my codebase again and again, and almost 50-80% of the cost of that task goes into finding files only.

Then I started thinking: if *I* had to search these files, what would I do? Would I just grep everything? No. I would open search, search around concepts, inspect related files, and follow how files connect to each other through LSP in VSCode. That’s where the knowledge graph idea came into my mind, and I built multiple MCP tools around it. I posted this on Reddit and boom, this was the real pain people were trying to solve. Two months in, there are many other tools now, but most are still using the standard way, whereas we do pre-injection. A person even did a good breakdown on this here: [https://ceaksan.com/en/pre-injection-vs-mcp-context-engineering](https://ceaksan.com/en/pre-injection-vs-mcp-context-engineering)

I mean, solving the real problem in a way where almost no one is doing it the right way feels great. We also did benchmarks on enterprise-grade asynchronous calls, and we were better in quality and cost too. I was always aware that quality shouldn’t be hindered, so I never cap on cost. If it needs to search around the codebase, there are no caps or restrictions. But for a bunch of tasks, we consistently come out 40–60% lower than vanilla Claude Code.  
You can see benchmarks on: [https://graperoot.dev/benchmarks](https://graperoot.dev/benchmarks)

Docs: [https://graperoot.dev/docs](https://graperoot.dev/docs)  
Discord: [https://graperoot.dev](https://graperoot.dev/)  
Open source tool: [https://github.com/kunal12203/Codex-CLI-Compact](https://github.com/kunal12203/Codex-CLI-Compact)



---

### Rank 3
**r/Anthropic** · score=2 · comments=1 · upvote_ratio=1.00 · age=8d [gh: 1] · [permalink](https://reddit.com/r/Anthropic/comments/1tho6i9/contextatlas_v10_build_with_opus_47_project_i/)

**ContextAtlas v1.0 — Build with Opus 4.7 project (I didn't make the hackathon, built it anyway); A new take on pre-computed context**

Backstory: when the "Build with Opus 4.7" hackathon was announced, I had the thesis but not the project. I was obsessing over the tokenomics of agents; how to make your tokens go further, and shared that angle in the application even without a concrete build in mind. The direction the tech world is heading, competing between co-workers, teams, or companies to see who can use the *most* tokens, feels unsustainable to me. In my mind, it should be who can produce the best work with as *few* tokens as possible. 

The application result came back and I wasn't selected. I still believed the project was worth building. After eight substantive cycles of work, v1.0 ships today and I am proud of my findings and the improvements I have felt in quality of code written with the aid of this tool.

**What it is:** ContextAtlas is an MCP server that runs underneath Claude Code and pre-computes a curated atlas of your codebase, fusing LSP-grade structural precision with architectural intent extracted from your ADRs by Opus 4.7. When Claude calls `get_symbol_context("OrderProcessor")`, it gets the symbol's signature, governing ADR constraints, recent commits, and related tests in one response. The thing it would otherwise spend 40 tool calls reconstructing.

    SYM OrderProcessor@src/orders/processor.ts:42 class
      SIG class OrderProcessor extends BaseProcessor<Order>
      INTENT ADR-07 hard "must be idempotent"
        RATIONALE "All order processing must be safely retryable."
      REFS 23 [billing:14 admin:9]
      GIT hot last=2026-03-14
      TESTS src/orders/processor.test.ts (+11)

**Why Opus 4.7 specifically:** the extraction pipeline takes prose ADRs and produces structured claims with severity labels, symbol candidates, and rationale. Frozen-prompt invariant; the `EXTRACTION_PROMPT` constant was validated empirically across 12 production ADRs (100% JSON parse, 169 claims extracted correctly) before the rest of the pipeline was scaffolded. Opus 4.7 at default effort handles this; smaller models tested at calibration time underperformed on the severity-classification axis. The same extraction prompt generalized cleanly across TypeScript, Python, Go, and Ruby codebases without per-language tuning, which I think is itself a meaningful data point about where Opus 4.7 sits on prose-to-structure tasks.

**Two paths to set it up:**

* **Skills path** (`/index-atlas`, `/generate-adrs`, `/prime-atlas`); subscription-bounded, no API key required. Best fit if you're already in Claude Code.
* **CLI path** (`contextatlas init && contextatlas index`); Anthropic API direct, \~$0.20-1 per incremental refresh, \~$5-15 first-time ADR scaffolding. Best fit for CI/CD integration.

Both produce structurally identical atlases.

**Numbers (with caveats):** Across hono (TypeScript), httpx (Python), cobra (Go), 45-72% token reduction on architectural-intent prompts with zero quality regression across measured axes. Quality measured under blind paired-mode LLM-judge methodology with pre-registered thresholds (paired-t at N=27 per axis). Factual correctness CLEAN distinguishable win; hallucination and actionability borderline-positive; completeness not distinguishable. 76% tie rate across base pairs confirms anonymization stripped condition-identifying signal cleanly. I wanted measurements, not vibes.

**Honest limits:** single-judge model (Sonnet 4.6) at v1.0; cross-vendor panel is post-launch work. Quantitative claims bounded to three benchmark repos. Tie- and trick-bucket prompts routinely show ContextAtlas net-negative; that's reported inline rather than buried. Favorable and unfavorable results both ship, including a v0.3 hypothesis of mine that got falsified at v0.5 and is documented as such.

**Install:**

    npm install -g contextatlas
    contextatlas init && contextatlas index
    # then add the MCP server entry to your Claude Code config (snippet in the README)

**What's next:** language adapters for Rust, Java, and C# are the obvious gaps, and the adapter interface is small and stable enough that they're realistic community contributions. v1.1 thesis is shaping up around developer onboarding flows and quality-validation work that was deferred from v0.8. External deps repos or documentation outside of the working repo have been tested and expanded, however polishing is set to be in v1.1 as well. 

Full write-up: [https://www.contextatlas.io/blog/v1.0.0](https://www.contextatlas.io/blog/v1.0.0)

Repo: [https://github.com/traviswye/ContextAtlas](https://github.com/traviswye/ContextAtlas)

Also launching on DevHunt today: [https://devhunt.org/tool/contextatlas](https://devhunt.org/tool/contextatlas); votes are very appreciated if you find ContextAtlas useful or an interesting approach.

Happy to answer anything about the Opus 4.7 extraction pipeline, the methodology, why I bet on FTS5+BM25 instead of embeddings, or anything else. Star the repo if you want to follow along, file an issue if it breaks for you on your codebase, and please be honest; this only gets better with feedback from people running it on real repos.

---

### Rank 4
**r/Anthropic** · score=0 · comments=0 · upvote_ratio=0.43 · age=55d [gh: 1] · [permalink](https://reddit.com/r/Anthropic/comments/1sav95i/we_opensourced_a_provideragnostic_ai_coding_app/)

**We open-sourced a provider-agnostic AI coding app -- here's the architecture of connecting to every major AI service**

I want to talk about the technical problem of building a provider-agnostic AI coding tool, because the engineering was more interesting than I expected.

**The core challenge:** how do you build one application that connects to fundamentally different AI backends -- CLI tools (Gemini), SDK-based agents (Codex, Copilot), and API-compatible endpoints (OpenRouter, Kimi, GLM) -- without your codebase turning into a mess of if-else chains?

**Here's what we built:**

The application is called Ptah. It's a VS Code extension and standalone Electron desktop app. The backend is 12 TypeScript libraries in an Nx monorepo. The interesting architectural bits:

**1. The Anthropic-Compatible Provider Registry**

We discovered that several providers (OpenRouter, Moonshot/Kimi, Z.AI/GLM) implement the Anthropic API protocol. So instead of writing separate integrations, we built a provider registry where adding a new provider is literally adding an object to an array:

    {
      id: 'moonshot',
      name: 'Moonshot (Kimi)',
      baseUrl: 'https://api.moonshot.ai/anthropic/',
      authEnvVar: 'ANTHROPIC_AUTH_TOKEN',
      staticModels: [{ id: 'kimi-k2', contextLength: 128000 }, ...]
    }

Claude Agent SDK handles routing. One adapter, many providers.

**2. CLI Agent Process Manager**

For agents that are actually separate processes (Gemini CLI, Codex, Copilot), we built an `AgentProcessManager` that handles spawning, output buffering, timeout management, and cross-platform process termination (SIGTERM on Unix, taskkill on Windows). A `CliDetectionService` auto-detects which agents are installed and registers their adapters.

The MCP server exposes 6 lifecycle tools: `ptah_agent_spawn`, `ptah_agent_status`, `ptah_agent_read`, `ptah_agent_steer`, `ptah_agent_stop`, `ptah_agent_list`. So your main AI agent can delegate work to other agents programmatically.

**3. Platform Abstraction**

The same codebase runs as both a VS Code extension and a standalone Electron app. We isolated all VS Code API usage behind platform abstraction interfaces (`IDiagnosticsProvider`, `IIDECapabilities`, `IWorkspaceProvider`). Only one file in the entire MCP library imports `vscode` directly, and it's conditionally loaded via DI.

The MCP server gracefully degrades on Electron -- LSP-dependent tools are filtered out, the system prompt adjusts, approval prompts auto-allow instead of showing webview UI.

**The full source is open (FSL-1.1-MIT):** [https://github.com/Hive-Academy/ptah-extension](https://github.com/Hive-Academy/ptah-extension)

If you're interested in multi-provider AI architecture or MCP server design, I'd love to hear how you're approaching similar problems.

Landing page: [https://ptah.live](https://ptah.live)

---

### Rank 5
**r/Anthropic** · score=2184 · comments=199 · upvote_ratio=0.98 · age=57d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1s8n865/claude_code_just_got_leaked_in_npm/)

**Claude code just got leaked in npm**

(no body — link/image post)

---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=1 · comments=0 · upvote_ratio=1.00 · age=43d [gh: 1] · [permalink](https://reddit.com/r/claude/comments/1slaqja/the_mcp_coding_toolkit_your_agent_desires/)

**The MCP Coding Toolkit Your Agent Desires!**

A little over a year ago we released the first version of [Serena](https://github.com/oraios/serena/).
What followed was 13 months of hard human work which recently culminated
in the first stable release.
Today, we present the first evaluation of Serena's impact on coding agents.

## Evaluation approach

Rather than reporting numbers on synthetic benchmarks,
we had the agents evaluate the added value of Serena's tools themselves.
We designed the methodology to be unbiased and representative,
and we've published it in full so you can run an eval on your own projects with your preferred harness.
The methodology is described [here](https://oraios.github.io/serena/04-evaluation/000_evaluation-intro.html).

## Selected results

**Opus 4.6 (high effort) in Claude Code, large Python codebase:**

> "Serena's IDE-backed semantic tools are the single most impactful addition to my toolkit -
> cross-file renames, moves, and reference lookups that would cost me 8–12 careful,
> error-prone steps collapse into one atomic call,
> and I would absolutely ask any developer I work with to set them up."

**GPT 5.4 (high) in Codex CLI, Java codebase:**

> "As a coding AI agent,
> I would ask my owner to add Serena because it gives me the missing IDE-level understanding of symbols,
> references, and refactorings,
> turning fragile text surgery into calmer, faster, more confident code changes where semantics matter."

## What's changed since earlier versions

This release of Serena gives coding agents true IDE-level code intelligence -
symbol lookup, cross-file reference resolution, and semantic refactorings 
(including rename, move, inline and propagating deletions).
The practical effect is that complex operations that would otherwise require many careful text-based tool calls
become single atomic operations,
with higher accuracy and lower token usage.
Serena's symbolic edit tools are an augmentation of built-in edits that will save tokens on almost every write.

**No other toolkit or harness currently on the market offers such features.**
Think of it this way: any serious programmer prefers using an IDE over a text editor, and Serena is the equivalent for your coding agents.

If you tried Serena before and were not convinced, we encourage you to give it another look.
The most common issues have been addressed, performance and UX have been overhauled.
A frequent complaint was that agents didn't remember to use Serena's tools -
we've added hooks to solve this.
Documentation has been significantly expanded, and setup has been simplified.

Join us on [Discord](https://discord.gg/cVUNQmnV4r).

## Beyond Raw LSP

Many clients offer some level of LSP support, but Serena's LSP integration goes well beyond raw LSP calls.
Serena adds substantial logic on top,
which is why it took a year to build
and why the results differ meaningfully from LSP integrations in other tools.

## Availability and Pricing

The LSP backend is free and fully open-source.
The JetBrains backend requires a paid plugin at $5/month -
this is our only source of revenue from the project.

## Background

**What Serena is not:** It is not slopware, a hype project that will die in a few months,
a toy or a proof of concept. It's also not backed by a big company, investors or sponsors.

This project represents over a year of focused work from my co-developer and me.
The many community contributions allowed us to support over 40 programming languages.
We have tens of thousands of active users and 23k GitHub stars,
but we think Serena is still underknown relative to what it offers.
If you work with coding agents, we'd encourage you to try it out!


---

### Rank 2
**r/claude** · score=2 · comments=2 · upvote_ratio=1.00 · age=61d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/claude/comments/1s5rmd3/one_claude_skill_which_has_100s_of_skills/)

**One Claude Skill which has 100s of skills combined together so that you don't have to miss later**

# 🛡️ BuildRight: The "Horizontal Layer of Truth" for AI Engineering

[](https://github.com/FastBuilderAI/buildright#%EF%B8%8F-buildright-the-horizontal-layer-of-truth-for-ai-engineering)

[](https://github.com/FastBuilderAI/memory) [](https://owasp.org/www-project-top-ten/) [](https://en.wikipedia.org/wiki/SOLID) [](https://github.com/FastBuilderAI/buildright#claude-plugin-integration)

**BuildRight** is an ontological engineering layer designed to ensure every line of code generated or reviewed by AI follows strict industry standards. It eliminates the need for manual [`claude.md`](http://claude.md) or [`agent.md`](http://agent.md) files by providing a structured, query-able memory of engineering best practices.

  
Opensource skill: [https://github.com/FastBuilderAI/buildright](https://github.com/FastBuilderAI/buildright)

https://preview.redd.it/50c85dbrzprg1.png?width=2880&format=png&auto=webp&s=0d474b2b0267e4baa067f4b5d372ffda87540689



---

### Rank 3
**r/claude** · score=1709 · comments=509 · upvote_ratio=0.89 · age=59d [media: link: v.redd.it] · [permalink](https://reddit.com/r/claude/comments/1s74kl8/anthropics_ceo_just_admitted_claude_is_designing/)

**Anthropic's CEO just admitted Claude is designing the next version of Claude. Engineers at Anthropic don't write code anymore. We are so cooked.**

Dario Amodei said it out loud.

Engineers at Anthropic don't write code. They let Claude write it, then review it. That's the job now.

But here's where it gets actually insane: at Anthropic, "writing code" means designing the next version of Claude itself. So Claude is being used to build Claude. Recursively. Right now. Not as a toy experiment, as the actual workflow.

In the last 52 days, the Claude team shipped 50+ major feature launches.

Let that sink in. 50 major features. 52 days. That is not a human-paced release cycle. That is something else entirely.

People have been arguing about "will AI replace developers" for two years like it's some hypothetical debate. Anthropic just casually revealed it's already happening at the lab building the AI. The most technically sophisticated engineers in the world have quietly transitioned into editors and reviewers.

The uncomfortable question nobody wants to ask: if the people who BUILD the AI don't write code anymore, what exactly is the junior developer job market going to look like in 18 months?

I'm not dooming. I'm asking you to look at what's actually happening and stop pretending the transition is slow or gradual.

We just watched a CEO describe an AI that is partially responsible for designing its own successor. In public. Casually. And it barely made the news.

---

### Rank 4
**r/claude** · score=1106 · comments=118 · upvote_ratio=0.97 · age=39d [gh: 2] · [permalink](https://reddit.com/r/claude/comments/1spef7j/my_full_claude_code_setup_after_months_of_daily/)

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

### Rank 5
**r/claude** · score=1173 · comments=85 · upvote_ratio=0.98 · age=61d · [permalink](https://reddit.com/r/claude/comments/1s51b5u/the_claude_code_skills_actually_worth_installing/)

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
