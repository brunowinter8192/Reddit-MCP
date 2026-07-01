# Layer-4 Validation — Tupel 7: "claude code cheap model delegate"

Query: `claude code cheap model delegate`
Expected Gold-Post: `1t1o43w` in r/ClaudeAI ([permalink](https://reddit.com/r/ClaudeAI/comments/1t1o43w/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeAI)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeAI** · score=1776 · comments=196 · upvote_ratio=0.97 · age=25d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1t1o43w/i_gave_claude_code_a_002call_coworker_and_stopped/)

**I gave Claude Code a $0.02/call coworker and stopped hitting Pro limits — here's the full setup**

Was hitting my weekly Pro limit by Wednesday every single week. Tried compact, Sonnet for simple tasks, tighter prompts — nothing worked.

Built a simple pattern: CLI scripts that delegate bulk file reading and boilerplate generation to Kimi K2.5 (any cheap model works). Claude calls them via Bash tool. [CLAUDE.md](http://CLAUDE.md) has routing rules for when to delegate vs when to use Claude's own intelligence.

Results after 3 weeks:

1. Haven't hit limits once
2. Kimi total spend: $0.38
3. Documentation updates went from \~5000 tokens to \~200 tokens

Wrote up the full implementation with code: [https://medium.com/@kunalbhardwaj598/i-was-burning-through-claude-codes-weekly-limit-in-3-days-here-s-how-i-fixed-it-0344c555abda](https://medium.com/@kunalbhardwaj598/i-was-burning-through-claude-codes-weekly-limit-in-3-days-here-s-how-i-fixed-it-0344c555abda)

Happy to answer questions about the setup.

Github Link: [https://github.com/imkunal007219/claude-coworker-model.git](https://github.com/imkunal007219/claude-coworker-model.git)

---

### Rank 2
**r/ClaudeAI** · score=40 · comments=13 · upvote_ratio=0.90 · age=6d [gh: 2] · [permalink](https://reddit.com/r/ClaudeAI/comments/1tjfyh0/i_used_claude_code_to_build_while_delegating/)

**I used Claude Code to build while delegating coding to Mistral/DeepSeek - 10 days, 57M tokens saved, over 90% costs savings, Claude quality result**

I've been running vibe-skill ( [https://github.com/pcx-wave/vibe-skill](https://github.com/pcx-wave/vibe-skill) ), a Claude Code skill that delegates coding tasks to Mistral Vibe instead of burning Claude tokens. I initially did that because couldn't bear with hitting session limits so fast on Pro plan, but didn't want to lose the quality of Claude's planning. Here's a breakdown after 10 days usage.

What it does: you type /vibeon <whatever>, Claude decomposes the task and delegates coding to Vibe, Claude reviews the diff and corrects if necessary. Vibe's token burn stays on the cheap model.

Vibe being agnostic, i tried with default model (Mistral medium 3.5) and Deepseek vs flash.

10-day results (254 runs, 57M tokens delegated)

By model:

| Model | Tokens | Actual cost | Claude equiv | Savings |
|---|---|---|---|---|
| DeepSeek V4 Flash | 29M | $4.13 | $92.16 | 95% |
| Mistral Medium 3.5 | 28M | $0 (pro sub) | $84.77 | 100% |

98% success rate across 254 runs. If something fails, Claude catches it and corrects.

Mistral tokens are usually 50% cheaper than Claudes, Deepseek tokens are 95% cheaper... however i'm also a pro subscriber of mistral so i get a huge quota of free tokens included with the sub (circa 1Bn). So with Mistral Pro, every delegation is $0 until quota is reached, at which point you switch to DeepSeek immediately (Mistral PAYG at $1.52/M is 10× more expensive than DeepSeek).

So at what monthly volume does DeepSeek alone cost more than the Mistral sub?

$18.36 mistral sub price / $0.14 per M deepseek token cost = 131M tokens/month

Below 131M → DeepSeek alone is cheaper, no Mistral subscription needed. Above 131M → Mistral Pro wins, and you get \~10× more headroom before hitting the quota.

More details in repo concerning orchestration flow: [https://github.com/pcx-wave/vibe-skill](https://github.com/pcx-wave/vibe-skill)

Did a similar skill with gemini [https://github.com/pcx-wave/gemini-skill](https://github.com/pcx-wave/gemini-skill) as i know they give cheap tokens too, but haven't practiced it as much yet because gemini isn't as configurable as vibe so delegation can be a bit flaky.

---

### Rank 3
**r/ClaudeAI** · score=0 · comments=13 · upvote_ratio=0.44 · age=14d [gh: 2] [media: image] · [permalink](https://reddit.com/r/ClaudeAI/comments/1tc1igd/i_offloaded_bulk_file_reading_from_claude_code_to/)

**I offloaded bulk file reading from Claude Code to a cheaper model for a week. Here are the numbers.**

Hey r/ClaudeAI — I use Claude Code a lot, and I noticed I was wasting a surprising amount of my usage limit on stuff that was basically just reading.

Big files, long diffs, Jira/Linear tickets with comment history, docs pages, repo spelunking. Useful context, but not always something I need Claude to consume raw.

So I built a small open-source sidecar tool called **Triss**. The rule is simple:

> Cheap model reads the bulky stuff. Claude gets the summary and does the thinking/editing.

This is not a Claude replacement. I still keep architecture, debugging, careful edits, and final judgment with Claude. Triss is for the boring high-token intake step.

### One week of actual usage

This is my real DeepSeek usage from May 6–13, 2026:

|                | Pro      | Flash    | **Total** |
|----------------|----------|----------|-----------|
| Requests       | 143      | 66       | **209**   |
| Input tokens   | 3.74M    | 2.10M    | **5.84M** |
| Output tokens  | 833K     | 156K     | **990K**  |
| Cost (USD)     | $1.88    | $0.34    | **$2.22** |

That came out to about **1 cent per request** on real coding work, not a benchmark.

The important part is not only the DeepSeek bill. It is that Claude never had to carry those raw 5.8M input tokens in its own context. A ticket or file bundle that might have eaten tens of thousands of Claude tokens becomes a short summary, and the main conversation stays lighter.

### What I delegate

The pattern that stuck for me:

- A single file over ~400 lines.
- 3+ files where I only need a structured summary.
- Jira/Linear/GitHub issues with comments and metadata.
- Web pages or docs pages.
- First-pass diff review.
- Commit message generation from a staged diff.

What I do *not* delegate:

- Architecture decisions.
- Hard debugging.
- Precise edits.
- Small questions where the delegation overhead is larger than the task.

### What the tool does

Triss can run as a CLI or as an MCP server, so Claude Code / Claude Desktop / Codex can call it as a native tool.

The commands I use most:

```bash
triss ask --paths src/foo.ts src/bar.ts --question "Summarize the control flow and risks"
triss fetch https://example.com/docs --question "Extract the setup steps"
triss review
triss commit-msg
triss usage --by-project
```

It also has tracker integrations for Jira, Confluence, Linear, GitHub, and GitLab, because ticket/API payloads were one of the biggest hidden context sinks in my workflow.

The default setup is DeepSeek, but it works with OpenAI-compatible endpoints too: DeepSeek, Kimi, Ollama, OpenRouter, etc.

### Credit where it is due

The original idea came from Kunal Bhardwaj's write-up:

https://medium.com/@kunalbhardwaj598/i-was-burning-through-claude-codes-weekly-limit-in-3-days-here-s-how-i-fixed-it-0344c555abda

and his proof of concept:

https://github.com/imkunal007219/claude-coworker-model

My version is basically that pattern made more specific to my own workflow: MCP tools, tracker integrations, review/commit helpers, usage logging, and path sandboxing for agent calls.

### Links

- GitHub: https://github.com/ayleen/triss-coworker
- Install: `npm install -g triss-coworker`
- Setup: `triss config wizard`

Open-source, MIT, unaffiliated with Anthropic. I do not get paid if you install it. I mostly wanted to share the numbers because "use a cheap model for bulk reading" sounded obvious to me in theory, but it only became habit once it was wired into Claude as a low-friction tool.

Happy to answer any questions.

---

### Rank 4
**r/ClaudeAI** · score=2 · comments=1 · upvote_ratio=1.00 · age=56d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1s9dx50/i_built_an_opensource_specialist_dispatch_adapter/)

**I built an open-source "Specialist Dispatch" adapter — let your cheap AI assistant delegate hard tasks to Claude Code**

Most of my AI assistant's work is lightweight — email triage, calendar, reminders, quick lookups. A cheap model handles that fine. But when I need real coding or deep analysis, I want Claude Code's full power.

So I built **expert-dispatch**: a simple adapter that lets your main assistant (running on any cheap model) delegate complex tasks to Claude Code CLI when it actually needs depth.

**How it works:**

    User: "Build me a REST API for task management"
    
    → Assistant (cheap model): "This needs expert work. Dispatching to Claude Code..."
      → dispatch-cc run --slug task-api --prompt "Create a Flask REST API..."
      → Claude Code works autonomously in a project directory
    → Assistant: "Done. CC created 4 files, all tests pass. Here's what it built..."
    

The assistant stays in "secretary mode" most of the time and only calls in the specialist when the task genuinely needs it. One shell command, structured JSON output, session continuity for follow-up.

**Features:**

* `run` — dispatch a task to Claude Code
* `resume` — continue with user feedback (CC picks up where it left off)
* `review` — independent quality review by a fresh CC session
* `status` / `list` / `search` — manage multiple projects
* Per-project directories with [`CLAUDE.md`](http://CLAUDE.md) for persistent context
* Audit trail with full JSON logs
* Works on both Linux and macOS

**It's not a framework** — it's a \~500-line bash script that does one thing well. The concept (which I'm calling the "Specialist Dispatch Pattern") is simple: cheap orchestrator + expensive specialist, connected by a thin adapter layer.

**GitHub:** [https://github.com/simonsysun/expert-dispatch](https://github.com/simonsysun/expert-dispatch)

I'm curious: how are others handling the "cheap model for routine work, strong model for hard tasks" pattern? Especially for non-coding tasks like research or writing?

---

### Rank 5
**r/ClaudeAI** · score=6 · comments=11 · upvote_ratio=0.72 · age=210d · [permalink](https://reddit.com/r/ClaudeAI/comments/1oj5yky/can_ai_replace_claude_codes_explore_agent/)

**can AI replace Claude Code's Explore agent?**

I blocked Claude Code's built-in Explore agent and replaced it with a custom attention-agent using TS-morph.

**The problem:**
Claude Code has an Explore agent that searches your codebase when you ask "where is X implemented?" or "find files related to Y."

It was:
- Slow (grep-based search)
- Looking in wrong places (no project graph understanding)
- Using low-cost models (Haiku) that returned irrelevant results
- Causing context loss (agent reads files → main agent forgets)

**The test:**
Replace Explore with a custom attention-agent that:
- Uses TS-morph (TypeScript compiler API) to understand code structure
- Returns file paths only (not content)
- Main agent reads the paths itself (zero context loss)

**How it works:**

1. **Claude Code hook intercepts Explore**

   Hook instructions (compressed):
   ```markdown
   # PreToolUse Hook: Block Explore, redirect to attention-agent

   When: Task tool with subagent_type="Explore"
   Action: Inject context

   Context injected:
   "Use attention-agent with Write + bun + ts-morph for file discovery (Explore disabled)

   Workflow:
   1. You (main) → ask attention-agent where to look
   2. Attention-agent → Write /tmp/attention-discover-{domain}-{keyword}-{uid}.ts + bun
   3. You (main) → batch read paths + decide

   Launch: Task tool with subagent_type='attention-agent'
   Prompt: 'Find files related to X. Use ts-morph: File Imports, Importers, Exports, Identifiers. Return paths only.'

   Outcome: Zero context loss + full control"
   ```

   See Claude Code docs for hook setup: https://docs.claude.com/en/docs/claude-code/hooks

2. **Attention-agent launches** (create `.claude/agents/attention-agent.md` in your repo)

   Agent instructions (compressed):
   ```markdown
   ---
   name: attention-agent
   description: Scans project for relevant files, returns paths only
   tools: Write, Bash(bun), Bash(fd), Bash(rg)
   model: haiku
   ---

   # RULE: Task → Domain → Scope (NOT whole project)

   Protocol:
   1. Map task → domain keyword
   2. Write /tmp/attention-discover-{domain}-{keyword}-{uid}.ts
   3. Use ts-morph: File Imports, Importers, Exports, Identifiers
   4. Run with bun
   5. Return paths only

   Template:
   ```typescript
   import { Project } from 'ts-morph'

   const project = new Project({ tsConfigFilePath: './tsconfig.json' })
   const keyword = 'KEYWORD'
   const domain = 'DOMAIN'

   const files = project.getSourceFiles()
     .filter(f => f.getFilePath().includes(`/src/${domain}`))

   const relevant = []
   for (const file of files) {
     if (file.getFullText().includes(keyword)) {
       relevant.push({
         path: file.getFilePath(),
         functions: file.getFunctions().map(f => f.getName()),
         imports: file.getImportDeclarations().map(i => i.getModuleSpecifierValue())
       })
     }
   }
   console.log(JSON.stringify(relevant, null, 2))
   ```
   ```

   Example execution:
   - Main agent: "Find files related to Telegram bot handlers"
   - Attention-agent writes: `/tmp/attention-discover-messaging-telegram-1730194912.ts`
   - Runs: `bun /tmp/attention-discover-messaging-telegram-1730194912.ts`

3. **Attention-agent runs script** (`bun /tmp/attention-discover-messaging-telegram-{uid}.ts`)
   - Analyzes project with TS-morph
   - Finds: File Imports, Importers, Exports, All Identifiers
   - Returns paths only:

   ```
   interface/telegram: not found
   interface/web: found (2 files)
   database: found (1 table schema)
   units/messaging: found (telegram.ts, handlers.ts)
   ```

4. **Main agent reads paths**
   - Gets file paths from attention-agent
   - Batch reads them (Read tool)
   - Makes decision with full context

**Why this works:**

**Context preservation:**
- Main agent reads files = remembers next task
- Delegation reads files = forgets context

**Speed:**
- TS-morph understands AST (not regex)
- Real project graph (functions, imports, dependencies)
- 10x faster than grep-based Explore

**Accuracy:**
- No hallucination (compiler API returns facts)
- No wrong places (follows import graph)

**The architecture:**

```
You: "Where is Telegram handler?"
  ↓
Main Agent: tries to use Explore
  ↓
PreToolUse Hook: blocks Explore → "use attention-agent instead"
  ↓
Main Agent: calls attention-agent
  ↓
Attention-Agent:
  - Writes /tmp/attention-discover-messaging-telegram-{uid}.ts
  - Runs with bun
  - Returns file paths
  ↓
Main Agent: batch reads paths → decides what to change
```

**Setup:**
- Create hook using Claude Code hook system (PreToolUse hook)
- Create agent: `.claude/agents/attention-agent.md` (standard Claude Code location)
- Hook documentation: https://docs.claude.com/en/docs/claude-code/hooks

**Why separation matters:**

Worker finds locations (fast, cheap model, no context needed).
You decide what to do (slow, expensive model, context preserved).

Worker leverage, not worker dependency.

**Critical insight:**
If worker reads content → main agent loses context → next task fails.
If worker returns paths → main agent reads → context preserved across tasks.

**The pattern:**
```
Main agent: "Find X"
Attention-agent: writes TS-morph script → runs → returns paths
Main agent: reads paths → makes decision
```

**Demo:** Watch the hook intercept Explore and call attention-agent (video is in Turkish, but you'll see the workflow)
https://youtu.be/hxseDqGaGSg

Try it yourself. Build your own attention-agent. Share what patterns you found.

**Tools:** TS-morph, Claude Code hooks (PreToolUse), custom agents

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeCode** · score=52 · comments=11 · upvote_ratio=0.96 · age=15d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1taza3t/claude_code_skill_that_delegates_coding_tasks_to/)

**Claude Code skill that delegates coding tasks to Mistral Vibe, saves ~2-4x on tokens, with mistral tokens at least 50% cheaper, and avoid hitting usage limits**

TLDR; title says it all - use CC to delegate to Mistral vibe, save tokens, costs and avoid hitting limits.   


Been using Claude Code for various side projects and kept hitting usage limits (i'm on Pro plan). At the same time i had Mistral Vibe which i did not use much because i appreciate CC's capacity to reason and structure its work.

So I'm sharing a skill that lets Claude Code delegate those tasks to Mistral Vibe while keeping Claude as the orchestrator - benefit from CC thinking and Mistral cheap labor. Vibe natively uses mistral-medium-3.5, inputs 1.5 USD/M tokens, output 7.5/M - to compare with Sonnet's 2x rates. I've observed in my usage i save 2x-4x claude tokens on big tasks. 

Repo: [github.com/pcx-wave/vibe-skill](http://github.com/pcx-wave/vibe-skill)

Type /vibe before each instruction.

Claude decomposes the task, writes a self-contained prompt for Vibe, runs vibe-delegate, supervises the streaming output in real time, then checks the git diff before reporting back.

I had to tweak the skill quite a bit to get to a reliable stage because Vibe can have some rough edges - detailed in repo. I can certainly still be improved. 

  
You need Vibe-CLI to use it. [https://docs.mistral.ai/mistral-vibe/terminal](https://docs.mistral.ai/mistral-vibe/terminal)

EDIT 13/5 : I've seen a few questions regarding this skill applied to other models. Note that Vibe can be configured to use any llm provider/model you want. Yes you can use vibe with deepseek/qwen/etc within. Your model would then access all vibe tools to do what it needs to. 

---

### Rank 2
**r/ClaudeCode** · score=6 · comments=13 · upvote_ratio=0.75 · age=39d · [permalink](https://reddit.com/r/ClaudeCode/comments/1spkciy/context_survival_in_claude_code_the_patterns_that/)

**Context survival in Claude Code: the patterns that actually moved the needle for me**

Seeing a lot of posts about context limits, compaction loss, and weekly caps. I've been running long multi-hour Opus 4.7 sessions across a pretty heavy workload and a few patterns have reliably pulled my end-of-session context from "compacted twice, scrambling" down to "under 30%, never compacted." Most of these are platform-agnostic and cheap to adopt. Sharing in case it helps.

1. Sub-agents are the single biggest lever.

Your main thread should be orchestration, not data collection. Every tool result lands in context; a 20-file grep sweep or a long PowerShell dump bloats you fast. Instead: spawn a Sonnet sub-agent, give it a specific question, have it return a short answer. The 50KB of intermediate tool results never touches your main conversation.

Rule of thumb: if a task needs 3+ tool calls and you don't need to see the intermediate output, delegate it. Parallel sub-agents for independent questions. The main thread only sees the synthesis.

This alone cut my context burn by more than half.

2. Write state to files, not to the conversation.

Anything you'll need to remember across a compaction, a session boundary, or a hand-off should live in a git-tracked file. Decisions, findings, open questions, current phase of a multi-step job.

The specific ritual that earned its keep: at around 75-80% context usage on any substantive session, write a "session-state" doc with the plan pointer, what's done, what's pending, what findings must not be re-derived, and the next step. If compaction fires, your next instance reads the doc and resumes instantly instead of re-deriving everything from a lossy summary.

Even if compaction never happens, the doc makes the eventual hand-off trivial.

3. Build skills (slash commands) for rituals you repeat.

If you find yourself re-typing the same protocol more than twice, turn it into a slash command in .claude/commands/. Mine include:

\- A session-close ritual (write log, update status file, commit)

\- A session-open ritual (read state, project next step)

\- A "refine my voice-dictated prompt" helper

\- A structured to-do capture

Every skill I build pays off twice: the ritual is consistent, and the prompt I'd otherwise type lives on disk instead of eating tokens every time I invoke it.

4. Prune your persistent docs aggressively.

If you have a CLAUDE.md, a STATUS.md, a lessons file, a memory index -- any of them can bloat silently. Resolved items, stale decisions, deferred-to-never ideas. They all cost context on every session start.

I just did a pass on my lessons file: 444 lines down to 64. Kept only actionable items and things with stated re-trigger conditions. Everything resolved or deferred-to-memory got cut. Your persistent docs are a product. Treat them like one.

5. Use the right model for the task.

Haiku for mechanical work (git ops, file moves, stubbing). Sonnet for most day-to-day (data collection, routine edits, reconciliation). Opus for orchestration, architecture, adversarial review, synthesis.

If you're burning Opus on a git add loop or a mkdir sweep, you're paying both in context and in your weekly cap. Explicit model routing in sub-agent briefs matters more than people realize.

6. Tune your tool outputs.

Whether you're on MCP tools, custom scripts, or CLI wrappers: default outputs are often kitchen-sink JSON. Return only the fields you actually need. A list endpoint returning 20 fields per record across 800 records will chew through context in a single call.

For CLI tools: --format, --query, jq filters. For custom tools: field projections at the source. Fast win, high leverage.

7. List-then-join beats per-item loops.

Related pattern: if you need data on N entities and a list endpoint exists, always list first (one tool call, disk), then join locally (zero context cost). Serial get\_<entity> loops over N greater than \~50 are a red flag. I had a session where a 286-item serial loop hung at item 121 after 55 minutes; replacement with a single list call plus local join took 4 minutes and produced identical results.

8. Isolate synthesis-heavy work in dedicated sub-agents.

If you're producing a long deliverable (a 14-page PDF, a large report, a detailed analysis), that generates a lot of intermediate context churn. Run it in a dedicated sub-agent so the authoring churn doesn't pollute your orchestration thread. Your main session sees only the final artifact.

9. Preserve plans before exiting plan mode.

If you use plan mode: write the approved plan to a git-tracked file before calling ExitPlanMode. The plan you see in the plan-mode UI is ephemeral. After compaction or a crash it's gone. The on-disk copy survives everything.

10. A word on Opus 4.7 specifically.

Anecdotally, 4.7 is noticeably terser in tool-call narration and commits to actions faster. That compounds with every other pattern in this list. If you were on 4.6 and felt constrained, it's worth a fresh try on 4.7 with these habits layered on.

\---

None of this is magic. It's mostly "treat your context window like a scarce resource and design your workflow around that constraint." The freak-out I keep seeing is people who expect the main thread to be a scratchpad, a tool-result dump, AND a synthesis space at the same time. It can't be all three on a long session. Pick one -- synthesis -- and push everything else to sub-agents and files.

Happy to elaborate on any of these or share specific skill/command examples if useful.

---

### Rank 3
**r/ClaudeCode** · score=4 · comments=7 · upvote_ratio=0.75 · age=1d · [permalink](https://reddit.com/r/ClaudeCode/comments/1tob0dc/reducing_claude_code_token_usage/)

**Reducing Claude Code Token Usage**

Just about every day someone complains about Anthropic's token usage, and since I no longer overrun my plan, I thought this approach might help someone. 

My first instinct working on a 559,000-line legacy Java codebase was to throw subagents at the problem. Spawn an Explore agent, let it read fifty files, get back a summary. The trouble is that subagents run on the same model as the main conversation, which means the same Anthropic tokens, often more of them, once you count the subagent reading the files, writing the summary, and the summary then entering the parent context. The savings I imagined were not there.

I didn’t encounter a real cost shift until I started collaborating across multiple models. The general idea is to delegate tasks that don’t require extensive thought, such as summarizing what’s in Java files, to cheaper, faster models via one or more MCP servers.  [As it turns out, I'm also convinced this led to fewer mistakes](https://czei.org/blog/multi-llm-spec-driven-development/), and software that works almost all of the time.

The actual MCP you use to delegate to other models doesn't matter. I use an old MCP server called PAL (renamed from Zen) to route to Gemini, GPT, and DeepSeek or Qwen, so a fifty-file code review or architecture analysis genuinely does not effect my Anthropic subscription.  Even paying API rates for the other models, it’s cheaper, especially if you specifically pick the appropriate model for the task: fast and cheap for code exploring, the frontier models for plan reviews, and the slightly older but still good frontier models for code reviews. I'm not saying everybody should use this particular MCP server, since newer ones are coming out every day that do similar things. 

Actions that are outsourced:

* codereview — mandatory before building significant changes per [CLAUDE.md](http://CLAUDE.md)
* precommit — mandatory before commits
* debug — investigation and fixes
* thinkdeep — code analysis spanning >3 files
* consensus — architecture decisions
* analyze — general code analysis
* refactor — refactoring proposals
* testgen — test generation
* docgen — documentation generation
* apilookup — API/SDK questions
* tracer — execution tracing
* chat — brainstorming
* challenge — adversarial critique

Beyond that, the techniques that move the needle are unglamorous: grep before reading, pull file windows with offset and limit instead of whole files, pipe build output through grep and tail before it ever reaches the conversation, and keep a memory system that preserves what was already figured out so the next session does not re-derive it from source. They require discipline about what enters the context window in the first place, but luckily, all of these practices are in the [CLAUDE.md](http://CLAUDE.md) and memory files, so I never have to remember.

Subagents still earn their keep, just not for the reason most people give. They isolate the main conversation from a thousand-line file or a noisy search result, which keeps the cache warm and the context window navigable across long sessions. That is real value. It just is not cheaper. If the goal is to get the most from your Anthropic subscription, route the heavy lifting to other models. 

And here is my justification for the advantages of using multiple models for every single stage of a project.  I initially started to use multiple models to increase the accuracy rate; token reduction on Anthropic was just a useful side effect.

[https://czei.org/blog/multi-llm-spec-driven-development/](https://czei.org/blog/multi-llm-spec-driven-development/)

---

### Rank 4
**r/ClaudeCode** · score=12 · comments=4 · upvote_ratio=0.94 · age=6d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1tjg3rt/i_used_claude_code_to_build_while_delegating/)

**I used Claude Code to build while delegating coding to Mistral/DeepSeek - 10 days, 57M tokens saved, over 90% costs savings, Claude quality result**

I've been running vibe-skill ( [https://github.com/pcx-wave/vibe-skill](https://github.com/pcx-wave/vibe-skill) ), a Claude Code skill that delegates coding tasks to Mistral Vibe instead of burning Claude tokens. I initially did that because couldn't bear with hitting session limits so fast on Pro plan, but didn't want to lose the quality of Claude's planning. Here's a breakdown after 10 days usage.

What it does: you type /vibeon <whatever>, Claude decomposes the task and delegates coding to Vibe, Claude reviews the diff and corrects if necessary. Vibe's token burn stays on the cheap model.

Vibe being agnostic, i tried with default model (Mistral medium 3.5) and Deepseek vs flash.

10-day results (254 runs, 57M tokens delegated)

By model:

| Model | Tokens | Actual cost | Claude equiv | Savings |
|---|---|---|---|---|
| DeepSeek V4 Flash | 29M | $4.13 | $92.16 | 95% |
| Mistral Medium 3.5 | 28M | $0 (pro sub) | $84.77 | 100% |

98% success rate across 254 runs. If something fails, Claude catches it and corrects.

Mistral tokens are usually 50% cheaper than Claudes, Deepseek tokens are 95% cheaper... however i'm also a pro subscriber of mistral so i get a huge quota of free tokens included with the sub (circa 1Bn). So with Mistral Pro, every delegation is $0 until quota is reached, at which point you switch to DeepSeek immediately (Mistral PAYG at $1.52/M is 10× more expensive than DeepSeek).

So at what monthly volume does DeepSeek alone cost more than the Mistral sub?

$18.36 mistral sub price / $0.14 per M deepseek token cost = 131M tokens/month

Below 131M → DeepSeek alone is cheaper, no Mistral subscription needed. Above 131M → Mistral Pro wins, and you get \~10× more headroom before hitting the quota.

More details in repo concerning orchestration flow: [https://github.com/pcx-wave/vibe-skill](https://github.com/pcx-wave/vibe-skill)

Did a similar skill with gemini [https://github.com/pcx-wave/gemini-skill](https://github.com/pcx-wave/gemini-skill) as i know they give cheap tokens too, but haven't practiced it as much yet because gemini isn't as configurable as vibe so delegation can be a bit flaky.

---

### Rank 5
**r/ClaudeCode** · score=2 · comments=11 · upvote_ratio=1.00 · age=81d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1rnop01/claude_code_agent_teams_are_team_agents_crippled/)

**Claude Code Agent Teams: Are Team Agents Crippled Without Subagent Access?**

I've been using Claude Code's Agent Teams feature extensively and ran into what I think is a fundamental efficiency problem. I did a systematic test to confirm.

# The Problem

**Team agents and subagents cannot spawn other agents.** The `Agent` tool simply doesn't exist in their toolset.

This means an Opus team agent that needs to explore the codebase can't spawn a cheap Haiku Explore subagent. It has to do all exploration itself - reading files, grepping, globbing - directly in its own expensive context window.

# What I Tested

I spawned multiple ephemeral subagents and team agents, asking each to list their tools and attempt spawning other agents.

|Capability|Main Session|Team Agents|Ephemeral Subagents|
|:-|:-|:-|:-|
|Agent spawning|Yes|**No**|**No**|
|Task tracking|Yes|Yes|No|
|Messaging|Yes|Yes|No|
|File/code/MCP tools|Yes|Yes|Yes|

There's no agent definition format to declare additional tools and no parameter to grant the Agent tool. It's hardcoded: only the main session gets it.

# Why This Matters

In the main session, you naturally delegate broad exploration to cheap Haiku subagents:

* "Explore the codebase and find all implementations of X" → Haiku scans 50 files, returns 5 relevant locations
* "Read these 20 files and summarize patterns" → Haiku batch-reads, returns a digest

This keeps your expensive Opus context clean and focused on decision-making.

**Inside team agents, this pattern breaks completely.** An Opus architect or implementer has to:

1. Grep/glob across the codebase itself (polluting context with raw search results)
2. Read potentially dozens of files (consuming expensive Opus tokens)
3. Do all mechanical verification work that Haiku could handle for a fraction of the cost

In my experience, roughly 40% of an agent's work is exploration/verification that doesn't need Opus-level intelligence. That's all running at full Opus pricing because team agents can't delegate downward.

# Workarounds (All Suboptimal)

1. **Codex/Gemini MCP:** Agents can call third party models via MCP, but it's a different model family. Not the same as spawning a Claude Haiku subagent with full tool access.
2. **Relay through main session:** Team agent messages the main session to spawn an explorer and relay results. Adds latency and manual coordination overhead because messages are fully asynchronous.
3. **Pre-spawn everything:** Spawn all exploration agents upfront. But you can't predict what an agent will need mid-task.

# What Would Fix This

* Allow agent definitions to declare tool access (e.g., `tools: [Agent]`)
* Add an `allowed_tools` parameter to the Agent() call
* Or create a scoped delegation tool that enables the cheap-model-for-exploration pattern without full Agent access
* Grant Agents general access to the Agent() call

The core issue: Claude Code's most powerful efficiency pattern - **delegate breadth to cheap models, reserve depth for expensive ones** \- stops working inside team agent contexts. Every team agent becomes a monolithic worker doing everything at full price, regardless of whether the task warrants it.

Has anyone found a way around this? It seems like I'm not the only one struggling with this [limitation](https://github.com/anthropics/claude-code/issues/19077).

Edit:

It seems like this restriction only applies to the in-process mode. Team agents spawned in the tmux process mode do have access to the Agent tool! Feel free to upvote this [issue](https://github.com/anthropics/claude-code/issues/31977) to get the in-process mode fixed.

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=1218 · comments=523 · upvote_ratio=0.90 · age=50d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1sfk639/claude_mythos_the_model_anthropic_is_too_scared/)

**Claude Mythos: The Model Anthropic is Too Scared to Release**

Source: [https://x.com/pankajkumar\_dev/status/2041750996196749547?s=20](https://x.com/pankajkumar_dev/status/2041750996196749547?s=20)

---

### Rank 2
**r/Anthropic** · score=508 · comments=207 · upvote_ratio=0.85 · age=41d [media: link: reddit.com] · [permalink](https://reddit.com/r/Anthropic/comments/1sn57ds/introducing_claude_opus_47_our_most_capable_opus/)

**Introducing Claude Opus 4.7, our most capable Opus model yet.**

It handles long-running tasks with more rigor, follows instructions more precisely, and verifies its own outputs before reporting back. You can hand off your hardest work with less supervision.

It also has substantially better vision. It can see images at more than three times the resolution and produces higher-quality interfaces, slides, and docs as a result.

Claude Opus 4.7 is available today on [claude.ai](http://claude.ai), the Claude Platform, and all major cloud platforms.

Read more: [https://www.anthropic.com/news/claude-opus-4-7](https://www.anthropic.com/news/claude-opus-4-7)



---

### Rank 3
**r/Anthropic** · score=764 · comments=102 · upvote_ratio=0.98 · age=184d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1p5pmyn/introducing_claude_opus_45_our_strongest_model_to/)

**Introducing Claude Opus 4.5: our strongest model to date**

Claude Opus 4.5 is a step forward in what AI systems can do, and a preview of changes in how work gets done.

It’s the best model in the world for coding, agents, and computer use. It’s also meaningfully better at everyday tasks like working with slides and spreadsheets. When we gave it our two-hour engineering assignment, it finished faster than any human ever has.

Claude Opus 4.5 is available today on our API and on all three major cloud platforms.

Learn more: [https://www.anthropic.com/news/claude-opus-4-5](https://www.anthropic.com/news/claude-opus-4-5)

---

### Rank 4
**r/Anthropic** · score=457 · comments=59 · upvote_ratio=0.96 · age=41d · [permalink](https://reddit.com/r/Anthropic/comments/1snorbg/the_biggest_nerf_in_anthropics_history_that/)

**The biggest nerf in Anthropic's history that nobody is talking about: Claude Opus 4.7 strips parameter support from the API, and the model is crippled because of it.**

Anthropic has inexplicably decided to gut all sampling parameter support whenever extended thinking is disabled. No temperature. No top\_p. No top\_k. API users are now locked at the default value of temperature = 1, which is absolutely devastating for anyone who does NOT want random token sampling contaminating their outputs.

Check this out, straight from the migration docs:

>**Sampling parameters removed.** Starting with Claude Opus 4.7, setting temperature, top\_p, or top\_k to any non-default value will return a 400 error. The safest migration path is to omit these parameters entirely from requests, and to use prompting to guide the model's behavior. If you were using temperature = 0 for determinism, note that it never guaranteed identical outputs.

>**Thinking content omitted by default.** Starting with Claude Opus 4.7, thinking content is omitted from the response by default. Thinking blocks still appear in the response stream, but their thinking field will be empty unless the caller explicitly opts in. This is a silent change, no error is raised, and response latency will be slightly improved. If reasoning outputs are needed, you can set display to "summarized" and opt back in with a one-line change.

Their entire justification boils down to a strawman: "If you were using temperature = 0 for determinism, note that it never guaranteed identical outputs." Uh what? Actual users who used parameters for programming never cared about determinism. We set temperature low because it stops the model from randomly sampling low-probability tokens. That's the whole point. I don't want to play the token lottery every time I send a request. When I'm generating long stretches of code, I want the model to pick the token it actually ranked as the most likely next step, not whatever long-tail oddity the dice happened to roll into frame.

Now, at a forced default of 1, every request is a roll of the dice. The model will routinely pull in low-probability tokens that never would have been sampled at lower temperatures, and there is absolutely nothing we can do about it.

And then there's the thinking change. They followed in Gemini's and OpenAIs footsteps and removed raw thinking, replacing it with summaries. I can't stress how awful this is. They were the final holdout. Silent change, no error, no opt-out by default. You have to go opt BACK IN just to see a sanitized, summarized version of the reasoning that used to be right there in plain view.

So what's the actual reason for all of this? They aren't saying it out loud, but it isn't subtle either. It's clearly NOT for the user's benefit or for performance gains. This is distillation defense, pure and simple. Anthropic is terrified of Chinese labs copying their models, and the solution they've landed on is to actively degrade the product for every paying API user on the planet.

Anthropic publicly named DeepSeek, Moonshot, and MiniMax for running industrial-scale distillation campaigns against Claude. Clean logits from a temp = 0 teacher model are the ideal training signal for a student model. Remove the ability to request clean sampling, and you poison the distillation process. Collateral damage is every legitimate developer who relied on temp = 0 for their actual job.

This is also probably a direct response to the way smart users have been reproducing model behavior, possibly including that incident where someone used temperature = 0 to reconstruct the Opus 4.5 "soul document" almost word for word, forcing them to publish it shortly after.

Model performance is being intentionally hobbled to force random token sampling on legitimate users, so adversarial labs have a harder time lifting weights or distilling behavior. We are collateral damage in a moat building exercise.

This is by far the biggest nerf Anthropic has ever shipped, and it's happening almost entirely under the radar. Disgusting for users. A major step backward for the API.

Wow.

THUMBS DOWN, Anthropic. 



---

### Rank 5
**r/Anthropic** · score=251 · comments=93 · upvote_ratio=0.90 · age=68d [media: link: reddit.com] · [permalink](https://reddit.com/r/Anthropic/comments/1rypfe4/i_build_a_better_ui_for_claude_code_that_i_now/)

**I build a better UI for Claude Code that i now use daily**

I used a mix of Claude Code and Codex everyday. i really liked the UI of Codex but wanted to use Claude models inside of it. Also i wanted a fully native liquid glass mac app.  
So i built it!

\- Uses your Claude CLI, no login needed (not a auth token)  
\- Run multiple agents at the same time  
\- Nice UI for subagents  
\- Git integration & Diff view  
\- Easy usage statistics  
\- Skills tab to install/uninstall and slash command to use them  
\- Of course light mode and dark mode  
\- Full permission or ask for approval  
\- Easy context overview of each thread  
\- Built in terminal  
And much more!

Now i use it daily also to build itself. It's almost fully finished and ready for release.  
You can get notified for early access here: [www.glasscode.app](http://www.glasscode.app)

You can watch a demo of it here: [https://www.youtube.com/watch?v=i5QGN2j5yMY](https://www.youtube.com/watch?v=i5QGN2j5yMY)

---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=7 · comments=4 · upvote_ratio=1.00 · age=96d [gh: 1] · [permalink](https://reddit.com/r/claude/comments/1ra4czy/opensourced_my_claudemd_with_multiagent/)

**Open-sourced my CLAUDE.md with multi-agent orchestration (Claude + Gemini + DeepSeek R1) to reduce cost while not impacting performance**

I've been running Claude Code/Desktop every day for my work. Claude eats through tokens fast when you let it do everything.

So I built a [CLAUDE.md](https://github.com/Arkya-AI/claude-md-multi-agent-orchestration) that routes tasks to the cheap yet best model for the job:

**5 models, each with a specific job:**

* **Claude Sonnet 4.6** — the default driver. Handles all code generation (<500 lines), orchestration, file I/O, and short responses. Stays in the driver's seat 90% of the time. Never gives up codebase context.
* **Claude Opus 4.6** — escalation only. Spawned as a sub-agent for single-shot architecture critiques and plan validation. For multi-turn complex work (big refactors, new project planning), Claude tells you to switch to Opus and tells you when to switch back. Not the default because it's 5x the cost.
* **Gemini 3 Flash** — all analysis over 300 words. Competitive reports, doc processing, summarization, PDF extraction. 1M context window, fast, cheap ($0.50/$3.00). Handles the bulk work that doesn't need codebase awareness.
* **Gemini 3.1 Pro** — multi-source research synthesis. When you need to combine conflicting data from 5+ sources into a structured report, or do deep competitive intelligence with web search grounding. The upgrade from Flash when synthesis quality matters ($2/$12).
* **DeepSeek R1** — logic validation and code review. After Claude writes >100 lines of code, R1 reviews it with chain-of-thought reasoning and catches bugs Claude missed. Also reviews implementation plans before execution. $0.55/$2.19 — that's 5.5x cheaper than Gemini Pro for reasoning tasks.
* **The routing is automatic.** The [CLAUDE.md](http://CLAUDE.md) has a mandatory "Delegation Gate" checklist that runs before every task. Code stays in Claude. Analysis goes to Gemini. Logic validation goes to R1. No manual model switching.

The routing is automatic based on task type. Claude writes the code, R1 reviews it, Gemini handles research. No manual switching.

**What's in the repo:**

* [`CLAUDE.md`](https://github.com/Arkya-AI/claude-md-multi-agent-orchestration) with the full delegation framework and routing rules
* Templates for session handoffs, decision records, source summaries (solves the context window problem across sessions)
* Slash commands (`/handoff`, `/process-doc`, `/status`)
* DeepSeek R1 MCP server setup (Node.js, \~80 lines)
* Worked examples showing the templates in action
* Docs on when to use subagents vs main agent, document processing protocol, archive rules

**The token savings are real.** Earlier I used to exhaust my weekly consumption in 2 to 3 days on $ 100 plan vs now I am able to last the full week with this orchestration.

[Github Repo](https://github.com/Arkya-AI/claude-md-multi-agent-orchestration)

MIT licensed. Feedback welcome.

---

### Rank 2
**r/claude** · score=1098 · comments=118 · upvote_ratio=0.97 · age=39d [gh: 2] · [permalink](https://reddit.com/r/claude/comments/1spef7j/my_full_claude_code_setup_after_months_of_daily/)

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

### Rank 3
**r/claude** · score=414 · comments=93 · upvote_ratio=0.90 · age=50d [media: link: i.redd.it] · [permalink](https://reddit.com/r/claude/comments/1sfbhan/what_if_anthropic_has_been_using_a_secret_model/)

**What if Anthropic has been using a secret model to build Claude for years?**

Hear me out.Mythos Preview just dropped benchmarks that make Opus 4.6 look like a student model. SWE-bench Pro: 77.8% vs 53.4%. Multimodal: 59% vs 27.1%.

That gap doesn’t happen overnight. That’s months of work.

Anthropic has publicly said they use Claude to write Claude -to improve prompts, review code, iterate on training. But if Mythos is this far ahead on coding… which model was actually doing that work for the last 6-12 months?

Not  Opus 4.6. Something better.

And if Mythos Preview is what they’re comfortable showing publicly - what’s the internal ceiling right now that we’re not seeing? Public benchmarks are always the floor, not the ceiling.

We’ve been using the student. They’ve been building with the teacher.

---

### Rank 4
**r/claude** · score=476 · comments=79 · upvote_ratio=0.96 · age=68d · [permalink](https://reddit.com/r/claude/comments/1ryrhrh/anthropic_just_shipped_messaging_integration_for/)

**Anthropic just shipped messaging integration for Claude Code. Direct OpenClaw competitor, no dedicated hardware needed.**

Claude Code Channels launched today. The short version: you can now DM your Claude Code session from Telegram or Discord and it processes requests with full tool access. File edits, test runs, git ops, the full toolkit.

If you've been following OpenClaw, this is the same value proposition: persistent AI coding agent you can reach from your phone at 2am to push a hotfix. But you don't need a Mac Mini, Docker, or OpenClaw's 500K lines of code and 70+ dependencies. It's a --channels flag and a bot token.

The tradeoffs vs OpenClaw are real though. Channels supports 2 platforms (Telegram, Discord). OpenClaw supports 20+. Channels is Claude-only. OpenClaw runs any model (KiloClaw lets you toggle between 500+). Channels requires a paid Anthropic plan ($20-200/mo). OpenClaw is free and open source.

For most developers who just want "text my AI coder from my phone" without the setup hassle, Channels is the path of least resistance now. Power users running multi-model setups across a dozen platforms still need OpenClaw's ecosystem.

Research preview, Pro and Max subscribers can opt in. Built on MCP with Bun as the runtime.

Since the topic has some depth to it, I wrote a [longer breakdown](https://brightbean.xyz/blog/claude-code-channels-anthropic-openclaw-killer/) of the technical stack

---

### Rank 5
**r/claude** · score=151 · comments=112 · upvote_ratio=0.92 · age=59d · [permalink](https://reddit.com/r/claude/comments/1s6tvbt/claude_code_opus_46_became_dumb/)

**claude code opus 4.6 became dumb**

recently (about a week ago) claude code 4.6, high effort mode started to act like sonnet 4.5 or even cheaper models.

it was good at searching and understanding codebase before applying any changes, but then it just applies in single turn and mostly incorrect. when I tell that it missed smth, it tells sorry then does hacky fix. At the moment it is unusable for me.

Anyone started to notice same behaviour? This almost happens everytime there is new model announcement.

Proof: [https://www.reddit.com/r/ClaudeAI/comments/1sifepi/amd\_ai\_directors\_analysis\_confirms\_lobotomization/](https://www.reddit.com/r/ClaudeAI/comments/1sifepi/amd_ai_directors_analysis_confirms_lobotomization/)

---
