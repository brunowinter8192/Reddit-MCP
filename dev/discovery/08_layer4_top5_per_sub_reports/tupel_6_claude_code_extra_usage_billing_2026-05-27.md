# Layer-4 Validation — Tupel 6: "claude code extra usage billing"

Query: `claude code extra usage billing`
Expected Gold-Post: `1svdm1w` in r/ClaudeAI ([permalink](https://reddit.com/r/ClaudeAI/comments/1svdm1w/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeAI)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeAI** · score=1476 · comments=202 · upvote_ratio=0.97 · age=32d [gh: 1] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1svdm1w/psa_the_string_hermesmd_in_your_git_commit/)

**PSA: The string "HERMES.md" in your git commit history silently routes Claude Code billing to extra usage — cost me $200**

TL;DR: If your git commits mention "HERMES.md" (uppercase), Claude Code quietly stops using your Max plan and starts billing you at API rates. Anthropic's support acknowledged the bug, thanked me for finding it, and refused a refund. Apparently their AI safety principles don't extend to your wallet.

  
**The story**

I'm on Max 20x ($200/month). Today Claude Code started throwing:

  
\> "You're out of extra usage. Add more at [claude.ai/settings/usage](http://claude.ai/settings/usage) and keep going."

  
Weird, because my plan dashboard showed 13% weekly usage and 0% current session. 86%+ capacity sitting right there, untouched.

  
$200.98 in extra usage — gone. Burned through the entire monthly limit on what should have been covered by my subscription.

  
I spent hours debugging this. Tried logout/login, different models, fresh installs. Nothing worked. Their support agent suggested \`claude logout && claude login\` — didn't fix it. Went through four rounds with an AI support bot that kept pasting the same scripted response. Finally gave up on support and did what apparently nobody at Anthropic could be bothered to do — actually diagnose the problem.

  
Went full binary search across repos and commit history. Cloned repos, tested orphan branches, isolated individual commits, narrowed down to specific strings. Hours of my Saturday gone. Until I found the trigger:

  
**The string "HERMES.md" (uppercase, with .md extension) in recent git commit messages.**

  
That's it. Claude Code includes recent commits in its system prompt, and something server-side sees "HERMES.md" and decides to route you to extra usage billing instead of your plan.

  
Minimal repro:

    # This FAILS with "out of extra usage" (routes to extra usage billing)
    mkdir /tmp/test-fail && cd /tmp/test-fail
    git init && echo test > test.txt && git add . && git commit -m "add HERMES.md"
    claude -p "say hello" --model "claude-opus-4-6[1m]"
    # => API Error: 400 "You're out of extra usage..."
    
    # This WORKS (routes to plan quota)
    mkdir /tmp/test-pass && cd /tmp/test-pass
    git init && echo test > test.txt && git add . && git commit -m "add hermes.md"
    claude -p "say hello" --model "claude-opus-4-6[1m]"
    # => "Hello!"
    

  
"AGENTS.md"? Fine. "README.md"? Fine. "HERMES" without .md? Fine. Lowercase "hermes.md"? Fine. Only uppercase "HERMES.md" triggers it. Make it make sense.

  
Bug report: [https://github.com/anthropics/claude-code/issues/53262](https://github.com/anthropics/claude-code/issues/53262)

  
**Anthropic support's response**

  
Here's where it gets good. Their AI support agent (oh, the irony) acknowledged the bug three separate times, calling it an "authentication routing issue." Then:

  
\> "I sincerely apologize for the disruption you experienced with the billing routing issue. We take service reliability very seriously. However, I need to let you know that we are unable to issue compensation for degraded service or technical errors that result in incorrect billing routing."

  
Translation: "Yes, our system charged you $200 through the wrong billing path because of a string in your git history. No, we won't give it back. But thanks for the QA work!"

  
So let me get this straight: I pay $200/month for Max 20x. I lose another $200 to a billing bug. I spend hours of my time doing Anthropic's QA for free. And the resolution is "thank you for your patience"? I'd like to bill Anthropic for my time at my contracting rate, but something tells me their refund bot would deny that too.

  
Anthropic: building the world's most advanced AI, but their refund policy is dumber than a regex match on commit messages.

  
I'm starting to think their support bot failed the same alignment training their models are famous for — it definitely doesn't have my best interests at heart. At least now I know why it's called "Anthropic" — because you'll need actual humans to get anything resolved, and they don't seem to have any available.

  
**Check your repos**

If you use Claude Code and have [HERMES.md](http://HERMES.md) anywhere in your recent commit history, you might be silently bleeding money right now. Check your extra usage at claude.ai/settings/usage.

  
[HERMES.md](http://HERMES.md) is a real convention in AI agent projects (it's a system prompt specification). This isn't some obscure edge case.

https://i.redd.it/pndh56zficxg1.gif



---

### Rank 2
**r/ClaudeAI** · score=960 · comments=141 · upvote_ratio=0.98 · age=58d [gh: 2] · [permalink](https://reddit.com/r/ClaudeAI/comments/1s7mkn3/psa_claude_code_has_two_cache_bugs_that_can/)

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
**r/ClaudeAI** · score=339 · comments=191 · upvote_ratio=0.99 · age=140d [media: image] · [permalink](https://reddit.com/r/ClaudeAI/comments/1q6lgde/is_it_just_me_or_claude_isnt_showing_current/)

**Is it just me, or Claude isn't showing current usage anymore?**

Opened the "Usage" tab on both Claude Desktop and Claude Web, and can't see the usage anymore. The Claude status page also doesn't show any issues.  
Is this a bug, or did they remove the usage checking?

---

### Rank 4
**r/ClaudeAI** · score=355 · comments=60 · upvote_ratio=0.95 · age=45d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1sj8o9l/why_claude_code_max_burns_limits_40_faster_with/)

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

### Rank 5
**r/ClaudeAI** · score=29 · comments=34 · upvote_ratio=0.63 · age=52d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeAI/comments/1sd8z2q/anthropic_isnt_the_only_reason_youre_hitting/)

**anthropic isn't the only reason you're hitting claude code limits. i did audit of 926 sessions and found a lot of the waste was on my side.**

Last 10 days, X and Reddit have been full of outrage about Anthropic's rate limit changes. Suddenly I was burning through a week's allowance in two days, but I was working on the same projects and my workflows hadn't changed. People on socials reporting the $200 Max plan is running dry in hours, some reporting unexplained ghost token usage. Some people went as far as reverse-engineering the Claude Code binary and found cache bugs causing 10-20x cost inflation. Anthropic did not acknowledge the issue. They were playing with the knobs in the background.

Like most, my work had completely stopped. I spend 8-10 hours a day inside Claude Code, and suddenly half my week was gone by Tuesday.

But being angry wasn't fixing anything. I realized, AI is getting commoditized. Subscriptions are the onboarding ramp. The real pricing model is tokens, same as electricity. You're renting intelligence by the unit. So as someone who depends on this tool every day, and would likely depend on something similar in future, I want to squeeze maximum value out of every token I'm paying for.

I started investigating with a basic question. How much context is loaded before I even type anything? iykyk, every Claude Code session starts with a base payload (system prompt, tool definitions, agent descriptions, memory files, skill descriptions, MCP schemas). You can run `/context` at any point in the conversation to see what's loaded. I ran it at session start and the answer was 45,000 tokens. I'd been on the 1M context window with a percentage bar in my statusline, so 45k showed up as \~5%. I never looked twice, or did the absolute count in my head. This same 45k, on the standard 200k window, is over 20% gone before you've said a word. And you're paying this 45k cost every turn.

Claude Code (and every AI assistant) doesn't maintain a persistent conversation. It's a stateless loop. Every single turn, the entire history gets rebuilt from scratch and sent to the model: system prompt, tool schemas, every previous message, your new message. All of it, every time. Prompt caching is how providers keep this affordable. They don't reload the parts that are common across turns, which saves 90% on those tokens. But keeping things cached costs money too, and Anthropic decided 5 minutes is the sweet spot. After that, the cache expires. Their incentives are aligned with you burning more tokens, not fewer. So on a typical turn, you're paying $0.50/MTok for the cached prefix and $5/MTok only for the new content at the end. The moment that cache expires, your next turn re-processes everything at full price. 10x cost jump, invisible to you.

So I went manic optimizing. I trimmed and redid my CLAUDE md and memory files, consolidated skill descriptions, turned off unused MCP servers, tightened the schema my memory hook was injecting on session start. Shaved maybe 4-5k tokens. 10% reduction. That felt good for an hour.

I got curious again and looked at where the other 40k was coming from. 20,000 tokens were system tool schema definitions. By default, Claude Code loads the full JSON schema for every available tool into context at session start, whether you use that tool or not. They really do want you to burn more tokens than required. Most users won't even know this is configurable. I didn't.

The setting is called enable\_tool\_search. It does deferred tool loading. Here's how to set it in your settings.json:

    "env": {
        "ENABLE_TOOL_SEARCH": "true"
    }

This setting only loads 6 primary tools and lazy-loads the rest on demand instead of dumping them all upfront. Starting context dropped from 45k to 20k and the system tool overhead went from 20k to 6k. 14,000 tokens saved on every single turn of every single session, from one line in a config file.

Some rough math on what that one setting was costing me. My sessions average 22 turns. 14,000 extra tokens per turn = 308,000 tokens per session that didn't need to be there. Across 858 sessions, that's 264 million tokens. At cache-read pricing ($0.50/MTok), that's $132. But over half my turns were hitting expired caches and paying full input price ($5/MTok), so the real cost was somewhere between $132 and $1,300. One default setting. And for subscription users, those are the same tokens counting against your rate limit quota.

That number made my head spin. One setting I'd never heard of was burning this much. What else was invisible? Anthropic has a built-in `/insights` command, but after running it once I didn't find it particularly useful for diagnosing where waste was actually happening. Claude Code stores every conversation as JSONL files locally under `~/.claude/projects/`, but there's no built-in way to get a real breakdown by session, cost per project, or what categories of work are expensive.

So I built a token usage auditor. It walks every JSONL file, parses every turn, loads everything into a SQLite database (token counts, cache hit ratios, tool calls, idle gaps, edit failures, skill invocations), and an insights engine ranks waste categories by estimated dollar amount. It also generates an interactive dashboard with 19 charts: cache trajectories per session, cost breakdowns by project and model, tool efficiency metrics, behavioral patterns, skill usage analysis.

https://reddit.com/link/1sd8z2q/video/71vrwvroletg1/player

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

The auditor also flags bash antipatterns (662 calls where Claude used `cat`, `grep`, `find` via bash instead of native Read/Grep/Glob tools) and edit retry chains (31 failed-edit-then-retry sequences). Both contribute to context bloat in the same compounding way. I also installed [RTK](https://github.com/jasonjmcghee/rtk) (a CLI proxy that filters and summarizes command outputs before they reach your LLM context) to cut down output token bloat from verbose shell commands. Found it on Twitter, worth checking out if you run a lot of bash-heavy workflows.

After seeing the cache expiry data, I built three hooks to make it visible before it costs anything:

* **Stop hook** — records the exact timestamp after every Claude turn, so the system knows when you went idle
* **UserPromptSubmit hook** — checks how long you've been idle since Claude's last response. If it's been more than 5 minutes, blocks your message once and warns you: "cache expired, this turn will re-process full context from scratch. run /compact first to reduce cost, or re-send to proceed."
* **SessionStart hook** — for resumed sessions, reads your last transcript, estimates how many cached tokens will need re-creation, and warns you before your first prompt

Before these hooks, cache expiry was invisible. Now I see it before the expensive turn fires. I can /compact to shrink context, or just proceed knowing what I'm paying. These hooks aren't part of the plugin yet (the UX of blocking a user's prompt needs more thought), but if there's demand I'll ship them.

I don't prefer /compact (which loses context) or resuming stale sessions (which pays for a full cache rebuild) for continuity. Instead I just /clear and start a new session. The memory plugin this auditor skill is part of auto-injects context from your previous session on startup, so the new session has what it needs without carrying 200k tokens of conversation history. When you clear the session, it maintains state of which session you cleared from. That means if you're working on 2 parallel threads in the same project, each clear gives the next session curated context of what you did in the last one. There's also a skill Claude can invoke to search and recall any past conversation. I wrote about the memory system in detail last month (link in comments). The token auditor is the latest addition to this plugin because I kept hitting limits and wanted visibility into why.

The plugin is called claude-memory, hosted on my open source claude code marketplace called claudest. The auditor is one skill (`/get-token-insights`). The plugin includes automatic session context injection on startup and clear, full conversation search across your history, and a learning extraction skill (inspired by the unreleased and leaked "dream" feature) that consolidates insights from past sessions into persistent memory files. First auditor run takes \~100 seconds for thousands of session files, then incremental runs take under 5 seconds.

Link to repo: [https://github.com/gupsammy/Claudest](https://github.com/gupsammy/Claudest)

the token insights skill is `/get-token-insights, as part of claude-memory plugin.`  
`Installation and setup is as easy as -`

    /plugin marketplace add gupsammy/claudest 
    /plugin install claude-memory@claudest

first run takes \~100s, then incremental. opens an interactive dashboard in your browser

the memory post i mentioned: [https://www.reddit.com/r/ClaudeCode/comments/1r1w397/comment/odt85ev/](https://www.reddit.com/r/ClaudeCode/comments/1r1w397/comment/odt85ev/)

the cache warning hooks are in my personal setup, not shipped yet.

if people want them i'll add them to the plugin. happy to answer questions about the data or the implementation.

**limitations worth noting:**

* the JSONL parsing depends on Claude Code's local file format, which isn't officially documented. works on the current format but could break if Anthropic changes it.
* dollar estimates use published API pricing (Opus 4.6: $5/MTok input, $25/MTok output, $0.50/MTok cache read). subscription plans don't map 1:1 to API costs. the relative waste rankings are what matter, not absolute dollar figures.
* "waste" is contextual. some cache rebuilds are unavoidable (you have to eat lunch). the point is visibility, not elimination.

One more thing. This auditor isn't only useful if you're a Claude Code user. If you're building with the Claude Code SDK, this skill applies observability directly to your agent sessions. And the underlying approach (parse the JSONL transcript, load into SQLite, surface patterns) generalizes to most CLI coding agents. They all work roughly the same way under the hood. As long as the agent writes a raw session file, you can observe the same waste patterns. I built this for Claude Code because that's what I use, but the architecture ports.

If you're burning through your limits faster than expected and don't know why, this gives you the data to see where it's actually going.

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeCode** · score=997 · comments=202 · upvote_ratio=0.99 · age=58d [gh: 2] · [permalink](https://reddit.com/r/ClaudeCode/comments/1s7mitf/psa_claude_code_has_two_cache_bugs_that_can/)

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
**r/ClaudeCode** · score=551 · comments=135 · upvote_ratio=0.93 · age=52d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sd8t5u/anthropic_isnt_the_only_reason_youre_hitting/)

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

### Rank 3
**r/ClaudeCode** · score=302 · comments=165 · upvote_ratio=0.97 · age=144d [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1q2xt1y/claude_usage_consumption_has_suddenly_become/)

**Claude usage consumption has suddenly become unreasonable**

https://preview.redd.it/xhvur33fn5bg1.png?width=1060&format=png&auto=webp&s=80836a118d280db9129977c14cd402b4b0ba1704

I’m on the 5× Max plan and I use Thinking mode ON in Claude Chat, not in Claude Code.

I usually keep a separate tab open to monitor usage, just to understand how much each conversation consumes. Until recently, usage was very predictable. It generally took around two to three messages to consume about one percent of usage with Thinking mode enabled.

Now this has changed Drastically

At the moment, a single message(even in claude chat) is consuming roughly 3% of usage(with thinking on). Nothing about my workflow has changed. I am using the same type of prompts, the same depth of messages, and the same Thinking mode in chat. The only thing that has changed is the usage behavior, and it feels extremely aggressive.

This makes longer or thoughtful conversations stressful to use, which defeats the whole point of having Thinking mode and paying for a higher-tier plan.

What makes this more frustrating is that this change happened without any clear explanation or transparency. It feels like users are being quietly pushed to use the product less while paying the same amount.

So yes, congrats to everyone constantly hyping “Opus this, Opus that.” If this is the outcome, we are now paying more to get less usable time.

At the very least, this needs clarification. Right now, the usage system feels unpredictable and discouraging for serious work.

---

### Rank 4
**r/ClaudeCode** · score=64 · comments=85 · upvote_ratio=0.83 · age=35d [media: image] · [permalink](https://reddit.com/r/ClaudeCode/comments/1st5y2s/changed_the_default_model_to_sonnet_and_1m/)

**Changed the default model to Sonnet and 1m context on Extra billing. I have cancelled my 30* max plan. Buying a M4 Max Studio.**

Over the past few months, 4.6 was gradually getting dumb and then 4.7 is equally dumber with strict restriction defaults on usage.

Completely fed up!

---

### Rank 5
**r/ClaudeCode** · score=0 · comments=77 · upvote_ratio=0.37 · age=52d [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1sdg1sx/paid_200_for_claude_code_max_hit_the_limit_in_3/)

**Paid $200 for Claude Code Max, hit the limit in 3 days, tried to upgrade — it said I'm already at the top. So where does my money go?**

Just a heads-up for anyone considering Claude Code Max — this is my experience.

I'm on the Max subscription (the highest tier available), and I burned through my usage limit in about 3 shots over 5 days. Mid-session, right in the middle of actual work, I got hit with:



"You've hit your limit · resets Apr 10, 11am (UTC) — run /extra-usage to finish what you're working on."



Fine. Annoying, but okay. So I ran /upgrade to see my options.

The response?



"You are already on the highest Max subscription plan. For additional usage, run /login to switch to an API usage-billed account."



So let me get this straight:



✅ I'm paying for the top tier

✅ I ran out in less than a one day 

✅ There's no higher plan

✅ The only fix is to switch to pay-per-token on top of my subscription



This isn't a limit issue — it's a pricing design issue. If the "Max" plan can't handle a few days of real coding sessions, it shouldn't be called Max. And the upsell to API billing after already paying $200/month feels like a trap.

Anyone else hitting this? Is there any actual workaround that doesn't involve paying twice?

https://preview.redd.it/0pzoujxmyftg1.png?width=811&format=png&auto=webp&s=6e93a33a4585f1b780c4b7acf165b8d693056f61

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=1232 · comments=276 · upvote_ratio=0.94 · age=38d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1sqcfvp/100_usage_after_my_first_ever_prompt_pro/)

**100% usage after my FIRST EVER PROMPT (pro subscription)**

I am absolutely astounded.. Is this really to be expected? I literally JUST got a Pro subscription, and my very first prompt nuked my daily usage limit and apparently 13% of my total weekly limit?

Are my expectations just way too high? Has something gone horribly wrong? Is this a known issue?

Extra "context";

* I'm using Claude Code beta plugin in Jetbrains Rider IDE.
* Fairly small non-production codebase for a C# Blazor project.
* Prompt started at \~9pm EST
* Prompt consumed a bit under 1k tokens in total
* "Baked for 43m 38s"

**EDIT:** Here was my prompt:

*"i am having considerable issues trying to get two-way data-binding to work on my blazor app. i have created a component base in my UI lib which handles raising events, calling a state change when values have changed, etc. setting a breakpoint in the beginning of \`SetBoundValueAsync\` and the breakpoint is only ever hit on startup when the page is first being rendered. my home screen is currently serving as a test page and when using the \`EnumSelect\` and the \`Textbox\`, changing those values in the UI never triggers the aforementioned breakpoint and the "Value: " labels are never updated"*

Fwiw, the codebase consists of a <50 line homepage in Razor which is effectively a test page. My UI library contains 4 WIP controls (each with small \`.razor\` and \`.razor.cs\` files) and a component base (just a C# class). The component base is the biggest part of the app and it's still under 200 lines and is all boiler plate prop decls and some WIP two-way data-binding code.

---

### Rank 2
**r/Anthropic** · score=0 · comments=22 · upvote_ratio=0.41 · age=53d · [permalink](https://reddit.com/r/Anthropic/comments/1scrxy2/normal_users_now_get_penalized_too_for_using/)

**Normal users now get penalized too - for using Oauth with Claude Code?**

I need a clear answer from others here, because this change doesn’t make sense to me

My setup (fully within TOS as far as I understand):

* Paid Max 20 plan
* Claude Desktop Mac (Opus) → normal interactive use
* Claude Code using Sonnet running on my own but seperate server. Auth via OAuth using my own Max 20 Plan (no API key, no sharing, no resale)

This was working fine and appeares completely valid after TOS:

* Claude Code is a first-party Anthropic tool
* OAuth login is officially supported
* No rate limit abuse, no reselling, no misuse

**Now I too get this email:**

>*as of April 4, third-party harnesses like OpenClaw connected to your Claude account now draw from extra usage instead of from your subscription.*

I used Sonnet yesterday and today (April 4 and 5) like the past 4 weeks  
I didnt notice any change  
I do NOT have extra usage activated in my Plan  
I didnt claim the 200$ yet nor do I see any extra usage in my billing dashboard

**But does the email to me mean - we regular users TOO are penalized now?**

---

### Rank 3
**r/Anthropic** · score=9 · comments=7 · upvote_ratio=1.00 · age=42d [media: image] · [permalink](https://reddit.com/r/Anthropic/comments/1smt98o/how_can_i_get_this_deal_on_claude_team_plan_i/)

**How can I get this deal on Claude Team Plan? I have a development team using Claude Code and also want these deals**

(no body — link/image post)

---

### Rank 4
**r/Anthropic** · score=1 · comments=0 · upvote_ratio=1.00 · age=14d · [permalink](https://reddit.com/r/Anthropic/comments/1tciu4g/claude_chrome_extension_using_extra_usage_even/)

**Claude Chrome extension using extra usage even though I have usage left?**

Anyone else seeing Claude / Claude Code's Chrome extension bill as extra usage even when regular usage still shows available? Trying to figure out if it's a hidden quota, session/cache bug, spend-limit setting, or something else. Any fixes?

---

### Rank 5
**r/Anthropic** · score=8 · comments=8 · upvote_ratio=1.00 · age=157d [media: link: reddit.com] · [permalink](https://reddit.com/r/Anthropic/comments/1ps2ng1/extra_usage_not_showing/)

**Extra usage not showing?**

Hello. I’m sorry, but I cannot find the answer to this anywhere. I mostly use Claude for creative writing, which requires constant revisiting and the like. Which means my usage ends quickly.

I’m a Pro user, and constantly hit my limit, both the 5-hourly and the weekly. I heard that there is an option for extra usage. However, I cannot find it, not on my phone nor on my laptop. The Assistant is useless. And apparently API tokens, which I purchased some, are not the same and cannot be of use here.

I’m aware that’s supposed to be on Settings/Usage, but I swear to you it’s not there.

Can anyone help me? Please and thank you!

---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=0 · comments=44 · upvote_ratio=0.47 · age=49d [media: self+attached] · [permalink](https://reddit.com/r/claude/comments/1sfojpg/anthropic_quietly_broke_claude_code_for_max_plan/)

**Anthropic quietly broke Claude Code for Max plan subscribers — now charges extra on top of $100/month**



edit: guys i did nothing special today and i am able to use cc again with my max sub. seems like they fixed it thank you!

https://preview.redd.it/uojcdgechztg1.png?width=1614&format=png&auto=webp&s=9feb9d164f0bdf5c85dec68908ca569d01adf9e2

I pay $100/month for Claude Max. Today my Claude Code CLI stopped working with a 400 error saying I need to "claim a $100 credit" and set up separate API billing.

Turns out Anthropic silently changed their billing model. Claude Code uses the API under the hood, and they've now separated API usage from your [claude.ai](http://claude.ai) plan. So your $100/month subscription? That's only for the web UI now.

I use Claude Code every single day. It's literally the main reason I'm paying for Max. And now I'm being told I need to pay *on top* of my subscription to keep using it? No email. No warning. Just a cryptic error.

I cancelled my subscription. I'm not paying $100/month for a web chat UI.

Is anyone else hit by this? Is there a plan that actually includes Claude Code properly? This feels like a bait and switch.

\`API Error: 400 {"type":"error","error":{"type":"invalid\_request\_error","message":"Third-party apps now draw from your extra usage, not your plan limits. We've added a $100 credit to get you started. Claim it at [claude.ai/settings/usage](http://claude.ai/settings/usage) and keep going."},"request\_id":"req\_<blurred>"}\`

---

### Rank 2
**r/claude** · score=33 · comments=22 · upvote_ratio=1.00 · age=168d [media: self+attached] · [permalink](https://reddit.com/r/claude/comments/1pjap8a/is_claude_suddenly_using_far_more_session/)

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
**r/claude** · score=185 · comments=80 · upvote_ratio=0.94 · age=63d [media: link: i.redd.it] · [permalink](https://reddit.com/r/claude/comments/1s3fnvn/in_just_5_minutes_100_usage_happened_yesterday/)

**In just 5 minutes 100% usage , happened yesterday!**

In just 5 minutes, i Hit 100% usage , happened yesterday!  
  
AND I LOST 10$ 1 minute later from my extra usage balance (and yes, another 10$ 3 day ago)! and what's worst, is that the model "OPUS-1M" was only waiting for a docker container to be built "no thinking, no writing...", then i found 10$ was vanished from my balance, LIKE WTF?

ANTHROPIC, THIS IS TOO MUCH! (+ NO SUPPORT CONTACT)

---

### Rank 4
**r/claude** · score=42 · comments=66 · upvote_ratio=0.84 · age=91d [media: link: i.redd.it] · [permalink](https://reddit.com/r/claude/comments/1rej85p/how_is_this_even_possible_ive_had_claude_for_2/)

**How is this even possible!? I've had claude for 2 days now and i keep hitting limits.**

I’m not doing anything crazy, just using Claude to help me troubleshoot and to write clear prompts/specs for Codex while I’m building a website. That means lots of back-and-forth plus screenshots/logs, so the context gets big fast. I’ve used ChatGPT for years and never hit limits like this, so I’m confused how I’ve already hit the Claude Pro limit twice in 24 hours. Is this normal with image-heavy, long-context threads, and what’s the best way to avoid it (model choice, starting new chats, summarizing, etc.)?

edit for clarity

---

### Rank 5
**r/claude** · score=62 · comments=46 · upvote_ratio=0.86 · age=53d [media: link: i.redd.it] · [permalink](https://reddit.com/r/claude/comments/1scp1u8/pretty_sweet_did_other_people_get_this/)

**Pretty sweet, did other people get this?**

Got a free $200 extra usage credit, just had to claim it in the usage and billing section of my profile.

---
