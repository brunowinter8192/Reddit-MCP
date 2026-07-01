# Layer-4 Validation — Tupel 1: "claude code workflow tips"

Query: `claude code workflow tips`
Expected Gold-Post: `1oivjvm` in r/ClaudeAI ([permalink](https://reddit.com/r/ClaudeAI/comments/1oivjvm/))
Gold-Post in top-5? YES (rank 1 in r/ClaudeAI)

---

## r/ClaudeAI (top 5 by Reddit relevance)

### Rank 1 — ⭐ GOLD-POST
**r/ClaudeAI** · score=2316 · comments=329 · upvote_ratio=0.98 · age=211d [gh: 1] · [permalink](https://reddit.com/r/ClaudeAI/comments/1oivjvm/claude_code_is_a_beast_tips_from_6_months_of/)

**Claude Code is a Beast – Tips from 6 Months of Hardcore Use**

*Quick pro-tip from a fellow lazy person: You can throw this book of a post into one of the many text-to-speech AI services like* [*ElevenLabs Reader*](https://elevenlabs.io/text-reader) *or* [*Natural Reader*](https://www.naturalreaders.com/online/) *and have it read the post for you* :)

Edit: Many of you are asking for a repo so I will make an effort to get one up in the next couple days. All of this is a part of a work project at the moment, so I have to take some time to copy everything into a fresh project and scrub any identifying info. I will post the link here when it's up. You can also follow me and I will post it on my profile so you get notified. Thank you all for the kind comments. I'm happy to share this info with others since I don't get much chance to do so in my day-to-day.

Edit (final?): I bit the bullet and spent the afternoon getting a github repo up for you guys. Just made a post with some additional info [here](https://www.reddit.com/r/ClaudeAI/comments/1ojqxbg/claude_code_is_a_beast_examples_repo_by_popular/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) or you can go straight to the source:

**🎯 Repository:** [https://github.com/diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase)

# Disclaimer

I made a post about six months ago sharing my experience after a week of hardcore use with Claude Code. It's now been about six months of hardcore use, and I would like to share some more tips, tricks, and word vomit with you all. I may have went a little overboard here so strap in, grab a coffee, sit on the toilet or whatever it is you do when doom-scrolling reddit.

I want to start the post off with a disclaimer: all the content within this post is merely me sharing what setup is working best for me currently and should not be taken as gospel or the only correct way to do things. It's meant to hopefully inspire you to improve your setup and workflows with AI agentic coding. I'm just a guy, and this is just like, my opinion, man.

Also, I'm on the 20x Max plan, so your mileage may vary. And if you're looking for vibe-coding tips, you should look elsewhere. If you want the best out of CC, then you should be working together with it: planning, reviewing, iterating, exploring different approaches, etc.

# Quick Overview

After 6 months of pushing Claude Code to its limits (solo rewriting 300k LOC), here's the system I built:

* Skills that actually auto-activate when needed
* Dev docs workflow that prevents Claude from losing the plot
* PM2 + hooks for zero-errors-left-behind
* Army of specialized agents for reviews, testing, and planning

Let's get into it.

# Background

I'm a software engineer who has been working on production web apps for the last seven years or so. And I have fully embraced the wave of AI with open arms. I'm not too worried about AI taking my job anytime soon, as it is a tool that I use to leverage my capabilities. In doing so, I have been building MANY new features and coming up with all sorts of new proposal presentations put together with Claude and GPT-5 Thinking to integrate new AI systems into our production apps. Projects I would have never dreamt of having the time to even consider before integrating AI into my workflow. And with all that, I'm giving myself a good deal of job security and have become the AI guru at my job since everyone else is about a year or so behind on how they're integrating AI into their day-to-day.

With my newfound confidence, I proposed a pretty large redesign/refactor of one of our web apps used as an internal tool at work. This was a pretty rough college student-made project that was forked off another project developed by me as an intern (created about 7 years ago and forked 4 years ago). This may have been a bit overly ambitious of me since, to sell it to the stakeholders, I agreed to finish a top-down redesign of this fairly decent-sized project (\~100k LOC) in a matter of a few months...all by myself. I knew going in that I was going to have to put in extra hours to get this done, even with the help of CC. But deep down, I know it's going to be a hit, automating several manual processes and saving a lot of time for a lot of people at the company.

It's now six months later... yeah, I probably should not have agreed to this timeline. I have tested the limits of both Claude as well as my own sanity trying to get this thing done. I completely scrapped the old frontend, as everything was seriously outdated and I wanted to play with the latest and greatest. I'm talkin' React 16 JS → React 19 TypeScript, React Query v2 → TanStack Query v5, React Router v4 w/ hashrouter → TanStack Router w/ file-based routing, Material UI v4 → MUI v7, all with strict adherence to best practices. The project is now at \~300-400k LOC and my life expectancy \~5 years shorter. It's finally ready to put up for testing, and I am incredibly happy with how things have turned out.

This used to be a project with insurmountable tech debt, ZERO test coverage, HORRIBLE developer experience (testing things was an absolute nightmare), and all sorts of jank going on. I addressed all of those issues with decent test coverage, manageable tech debt, and implemented a command-line tool for generating test data as well as a dev mode to test different features on the frontend. During this time, I have gotten to know CC's abilities and what to expect out of it.

# A Note on Quality and Consistency

I've noticed a recurring theme in forums and discussions - people experiencing frustration with usage limits and concerns about output quality declining over time. I want to be clear up front: I'm not here to dismiss those experiences or claim it's simply a matter of "doing it wrong." Everyone's use cases and contexts are different, and valid concerns deserve to be heard.

That said, I want to share what's been working for me. In my experience, CC's output has actually improved significantly over the last couple of months, and I believe that's largely due to the workflow I've been constantly refining. My hope is that if you take even a small bit of inspiration from my system and integrate it into your CC workflow, you'll give it a better chance at producing quality output that you're happy with.

Now, let's be real - there are absolutely times when Claude completely misses the mark and produces suboptimal code. This can happen for various reasons. First, AI models are stochastic, meaning you can get widely varying outputs from the same input. Sometimes the randomness just doesn't go your way, and you get an output that's legitimately poor quality through no fault of your own. Other times, it's about how the prompt is structured. There can be significant differences in outputs given slightly different wording because the model takes things quite literally. If you misword or phrase something ambiguously, it can lead to vastly inferior results.

# Sometimes You Just Need to Step In

Look, AI is incredible, but it's not magic. There are certain problems where pattern recognition and human intuition just win. If you've spent 30 minutes watching Claude struggle with something that you could fix in 2 minutes, just fix it yourself. No shame in that. Think of it like teaching someone to ride a bike, sometimes you just need to steady the handlebars for a second before letting go again.

I've seen this especially with logic puzzles or problems that require real-world common sense. AI can brute-force a lot of things, but sometimes a human just "gets it" faster. Don't let stubbornness or some misguided sense of "but the AI should do everything" waste your time. Step in, fix the issue, and keep moving.

I've had my fair share of terrible prompting, which usually happens towards the end of the day where I'm getting lazy and I'm not putting that much effort into my prompts. And the results really show. So next time you are having these kinds of issues where you think the output is way worse these days because you think Anthropic shadow-nerfed Claude, I encourage you to take a step back and reflect on how you are prompting.

**Re-prompt often.** You can hit double-esc to bring up your previous prompts and select one to branch from. You'd be amazed how often you can get way better results armed with the knowledge of what you don't want when giving the same prompt. All that to say, there can be many reasons why the output quality seems to be worse, and it's good to self-reflect and consider what you can do to give it the best possible chance to get the output you want.

As some wise dude somewhere probably said, "Ask not what Claude can do for you, ask what context you can give to Claude" \~ Wise Dude

Alright, I'm going to step down from my soapbox now and get on to the good stuff.

# My System

I've implemented a lot changes to my workflow as it relates to CC over the last 6 months, and the results have been pretty great, IMO.

# Skills Auto-Activation System (Game Changer!)

This one deserves its own section because it completely transformed how I work with Claude Code.

# The Problem

So Anthropic releases this Skills feature, and I'm thinking "this looks awesome!" The idea of having these portable, reusable guidelines that Claude can reference sounded perfect for maintaining consistency across my massive codebase. I spent a good chunk of time with Claude writing up comprehensive skills for frontend development, backend development, database operations, workflow management, etc. We're talking thousands of lines of best practices, patterns, and examples.

And then... nothing. Claude just wouldn't use them. I'd literally use the exact keywords from the skill descriptions. Nothing. I'd work on files that should trigger the skills. Nothing. It was incredibly frustrating because I could see the potential, but the skills just sat there like expensive decorations.

# The "Aha!" Moment

That's when I had the idea of using **hooks**. If Claude won't automatically use skills, what if I built a system that MAKES it check for relevant skills before doing anything?

So I dove into Claude Code's hook system and built a multi-layered auto-activation architecture with TypeScript hooks. And it actually works!

# How It Works

I created two main hooks:

**1. UserPromptSubmit Hook** (runs BEFORE Claude sees your message):

* Analyzes your prompt for keywords and intent patterns
* Checks which skills might be relevant
* Injects a formatted reminder into Claude's context
* Now when I ask "how does the layout system work?" Claude sees a big "🎯 SKILL ACTIVATION CHECK - Use project-catalog-developer skill" (project catalog is a large complex data grid based feature on my front end) before even reading my question

**2. Stop Event Hook** (runs AFTER Claude finishes responding):

* Analyzes which files were edited
* Checks for risky patterns (try-catch blocks, database operations, async functions)
* Displays a gentle self-check reminder
* "Did you add error handling? Are Prisma operations using the repository pattern?"
* Non-blocking, just keeps Claude aware without being annoying

# skill-rules.json Configuration

I created a central configuration file that defines every skill with:

* **Keywords**: Explicit topic matches ("layout", "workflow", "database")
* **Intent patterns**: Regex to catch actions ("(create|add).\*?(feature|route)")
* **File path triggers**: Activates based on what file you're editing
* **Content triggers**: Activates if file contains specific patterns (Prisma imports, controllers, etc.)

Example snippet:

    {
      "backend-dev-guidelines": {
        "type": "domain",
        "enforcement": "suggest",
        "priority": "high",
        "promptTriggers": {
          "keywords": ["backend", "controller", "service", "API", "endpoint"],
          "intentPatterns": [
            "(create|add).*?(route|endpoint|controller)",
            "(how to|best practice).*?(backend|API)"
          ]
        },
        "fileTriggers": {
          "pathPatterns": ["backend/src/**/*.ts"],
          "contentPatterns": ["router\\.", "export.*Controller"]
        }
      }
    }

# The Results

Now when I work on backend code, Claude automatically:

1. Sees the skill suggestion before reading my prompt
2. Loads the relevant guidelines
3. Actually follows the patterns consistently
4. Self-checks at the end via gentle reminders

**The difference is night and day.** No more inconsistent code. No more "wait, Claude used the old pattern again." No more manually telling it to check the guidelines every single time.

# Following Anthropic's Best Practices (The Hard Way)

After getting the auto-activation working, I dove deeper and found Anthropic's official best practices docs. Turns out I was doing it wrong because they recommend keeping the main SKILL.md file **under 500 lines** and using progressive disclosure with resource files.

Whoops. My frontend-dev-guidelines skill was 1,500+ lines. And I had a couple other skills over 1,000 lines. These monolithic files were defeating the whole purpose of skills (loading only what you need).

So I restructured everything:

* **frontend-dev-guidelines**: 398-line main file + 10 resource files
* **backend-dev-guidelines**: 304-line main file + 11 resource files

Now Claude loads the lightweight main file initially, and only pulls in detailed resource files when actually needed. Token efficiency improved 40-60% for most queries.

# Skills I've Created

Here's my current skill lineup:

**Guidelines & Best Practices:**

* `backend-dev-guidelines` \- Routes → Controllers → Services → Repositories
* `frontend-dev-guidelines` \- React 19, MUI v7, TanStack Query/Router patterns
* `skill-developer` \- Meta-skill for creating more skills

**Domain-Specific:**

* `workflow-developer` \- Complex workflow engine patterns
* `notification-developer` \- Email/notification system
* `database-verification` \- Prevent column name errors (this one is a guardrail that actually blocks edits!)
* `project-catalog-developer` \- DataGrid layout system

All of these automatically activate based on what I'm working on. It's like having a senior dev who actually remembers all the patterns looking over Claude's shoulder.

# Why This Matters

Before skills + hooks:

* Claude would use old patterns even though I documented new ones
* Had to manually tell Claude to check BEST\_PRACTICES.md every time
* Inconsistent code across the 300k+ LOC codebase
* Spent too much time fixing Claude's "creative interpretations"

After skills + hooks:

* Consistent patterns automatically enforced
* Claude self-corrects before I even see the code
* Can trust that guidelines are being followed
* Way less time spent on reviews and fixes

If you're working on a large codebase with established patterns, I cannot recommend this system enough. The initial setup took a couple of days to get right, but it's paid for itself ten times over.

# CLAUDE.md and Documentation Evolution

In a post I wrote 6 months ago, I had a section about rules being your best friend, which I still stand by. But my CLAUDE.md file was quickly getting out of hand and was trying to do too much. I also had this massive BEST\_PRACTICES.md file (1,400+ lines) that Claude would sometimes read and sometimes completely ignore.

So I took an afternoon with Claude to consolidate and reorganize everything into a new system. Here's what changed:

# What Moved to Skills

Previously, BEST\_PRACTICES.md contained:

* TypeScript standards
* React patterns (hooks, components, suspense)
* Backend API patterns (routes, controllers, services)
* Error handling (Sentry integration)
* Database patterns (Prisma usage)
* Testing guidelines
* Performance optimization

**All of that is now in skills** with the auto-activation hook ensuring Claude actually uses them. No more hoping Claude remembers to check BEST\_PRACTICES.md.

# What Stayed in CLAUDE.md

Now CLAUDE.md is laser-focused on **project-specific info** (only \~200 lines):

* Quick commands (`pnpm pm2:start`, `pnpm build`, etc.)
* Service-specific configuration
* Task management workflow (dev docs system)
* Testing authenticated routes
* Workflow dry-run mode
* Browser tools configuration

# The New Structure

    Root CLAUDE.md (100 lines)
    ├── Critical universal rules
    ├── Points to repo-specific claude.md files
    └── References skills for detailed guidelines
    
    Each Repo's claude.md (50-100 lines)
    ├── Quick Start section pointing to:
    │   ├── PROJECT_KNOWLEDGE.md - Architecture & integration
    │   ├── TROUBLESHOOTING.md - Common issues
    │   └── Auto-generated API docs
    └── Repo-specific quirks and commands

**The magic:** Skills handle all the "how to write code" guidelines, and CLAUDE.md handles "how this specific project works." Separation of concerns for the win.

# Dev Docs System

This system, out of everything (besides skills), I think has made the most impact on the results I'm getting out of CC. Claude is like an extremely confident junior dev with extreme amnesia, losing track of what they're doing easily. This system is aimed at solving those shortcomings.

The dev docs section from my CLAUDE.md:

    ### Starting Large Tasks
    
    When exiting plan mode with an accepted plan: 1.**Create Task Directory**:
    mkdir -p ~/git/project/dev/active/[task-name]/
    
    2.**Create Documents**:
    
    - `[task-name]-plan.md` - The accepted plan
    - `[task-name]-context.md` - Key files, decisions
    - `[task-name]-tasks.md` - Checklist of work
    
    3.**Update Regularly**: Mark tasks complete immediately
    
    ### Continuing Tasks
    
    - Check `/dev/active/` for existing tasks
    - Read all three files before proceeding
    - Update "Last Updated" timestamps

These are documents that always get created for every feature or large task. Before using this system, I had many times when I all of a sudden realized that Claude had lost the plot and we were no longer implementing what we had planned out 30 minutes earlier because we went off on some tangent for whatever reason.

# My Planning Process

My process starts with planning. **Planning is king**. If you aren't at a minimum using planning mode before asking Claude to implement something, you're gonna have a bad time, mmm'kay. You wouldn't have a builder come to your house and start slapping on an addition without having him draw things up first.

When I start planning a feature, I put it into planning mode, even though I will eventually have Claude write the plan down in a markdown file. I'm not sure putting it into planning mode necessary, but to me, it feels like planning mode gets better results doing the research on your codebase and getting all the correct context to be able to put together a plan.

I created a `strategic-plan-architect` subagent that's basically a planning beast. It:

* Gathers context efficiently
* Analyzes project structure
* Creates comprehensive structured plans with executive summary, phases, tasks, risks, success metrics, timelines
* Generates three files automatically: plan, context, and tasks checklist

But I find it really annoying that you can't see the agent's output, and even more annoying is if you say no to the plan, it just kills the agent instead of continuing to plan. So I also created a custom slash command (`/dev-docs`) with the same prompt to use on the main CC instance.

Once Claude spits out that beautiful plan, I take time to review it thoroughly. **This step is really important.** Take time to understand it, and you'd be surprised at how often you catch silly mistakes or Claude misunderstanding a very vital part of the request or task.

More often than not, I'll be at 15% context left or less after exiting plan mode. But that's okay because we're going to put everything we need to start fresh into our dev docs. Claude usually likes to just jump in guns blazing, so I immediately slap the ESC key to interrupt and run my `/dev-docs` slash command. The command takes the approved plan and creates all three files, sometimes doing a bit more research to fill in gaps if there's enough context left.

And once I'm done with that, I'm pretty much set to have Claude fully implement the feature without getting lost or losing track of what it was doing, even through an auto-compaction. I just make sure to remind Claude every once in a while to update the tasks as well as the context file with any relevant context. And once I'm running low on context in the current session, I just run my slash command `/update-dev-docs`. Claude will note any relevant context (with next steps) as well as mark any completed tasks or add new tasks before I compact the conversation. And all I need to say is "continue" in the new session.

During implementation, depending on the size of the feature or task, I will specifically tell Claude to only implement one or two sections at a time. That way, I'm getting the chance to go in and review the code in between each set of tasks. And periodically, I have a subagent also reviewing the changes so I can catch big mistakes early on. If you aren't having Claude review its own code, then I highly recommend it because it saved me a lot of headaches catching critical errors, missing implementations, inconsistent code, and security flaws.

# PM2 Process Management (Backend Debugging Game Changer)

This one's a relatively recent addition, but it's made debugging backend issues so much easier.

# The Problem

My project has seven backend microservices running simultaneously. The issue was that Claude didn't have access to view the logs while services were running. I couldn't just ask "what's going wrong with the email service?" - Claude couldn't see the logs without me manually copying and pasting them into chat.

# The Intermediate Solution

For a while, I had each service write its output to a timestamped log file using a `devLog` script. This worked... okay. Claude could read the log files, but it was clunky. Logs weren't real-time, services wouldn't auto-restart on crashes, and managing everything was a pain.

# The Real Solution: PM2

Then I discovered PM2, and it was a game changer. I configured all my backend services to run via PM2 with a single command: `pnpm pm2:start`

**What this gives me:**

* Each service runs as a managed process with its own log file
* **Claude can easily read individual service logs in real-time**
* Automatic restarts on crashes
* Real-time monitoring with `pm2 logs`
* Memory/CPU monitoring with `pm2 monit`
* Easy service management (`pm2 restart email`, `pm2 stop all`, etc.)

**PM2 Configuration:**

    // ecosystem.config.jsmodule.exports = {
      apps: [
        {
          name: 'form-service',
          script: 'npm',
          args: 'start',
          cwd: './form',
          error_file: './form/logs/error.log',
          out_file: './form/logs/out.log',
        },
    // ... 6 more services
      ]
    };

**Before PM2:**

    Me: "The email service is throwing errors"
    Me: [Manually finds and copies logs]
    Me: [Pastes into chat]
    Claude: "Let me analyze this..."

**The debugging workflow now:**

    Me: "The email service is throwing errors"
    Claude: [Runs] pm2 logs email --lines 200
    Claude: [Reads the logs] "I see the issue - database connection timeout..."
    Claude: [Runs] pm2 restart email
    Claude: "Restarted the service, monitoring for errors..."

Night and day difference. Claude can autonomously debug issues now without me being a human log-fetching service.

**One caveat:** Hot reload doesn't work with PM2, so I still run the frontend separately with `pnpm dev`. But for backend services that don't need hot reload as often, PM2 is incredible.

# Hooks System (#NoMessLeftBehind)

The project I'm working on is multi-root and has about eight different repos in the root project directory. One for the frontend and seven microservices and utilities for the backend. I'm constantly bouncing around making changes in a couple of repos at a time depending on the feature.

And one thing that would annoy me to no end is when Claude forgets to run the build command in whatever repo it's editing to catch errors. And it will just leave a dozen or so TypeScript errors without me catching it. Then a couple of hours later I see Claude running a build script like a good boy and I see the output: "There are several TypeScript errors, but they are unrelated, so we're all good here!"

No, we are not good, Claude.

# Hook #1: File Edit Tracker

First, I created a **post-tool-use hook** that runs after every Edit/Write/MultiEdit operation. It logs:

* Which files were edited
* What repo they belong to
* Timestamps

Initially, I made it run builds immediately after each edit, but that was stupidly inefficient. Claude makes edits that break things all the time before quickly fixing them.

# Hook #2: Build Checker

Then I added a **Stop hook** that runs when Claude finishes responding. It:

1. Reads the edit logs to find which repos were modified
2. Runs build scripts on each affected repo
3. Checks for TypeScript errors
4. If < 5 errors: Shows them to Claude
5. If ≥ 5 errors: Recommends launching auto-error-resolver agent
6. Logs everything for debugging

Since implementing this system, I've not had a single instance where Claude has left errors in the code for me to find later. The hook catches them immediately, and Claude fixes them before moving on.

# Hook #3: Prettier Formatter

This one's simple but effective. After Claude finishes responding, automatically format all edited files with Prettier using the appropriate `.prettierrc` config for that repo.

No more going into to manually edit a file just to have prettier run and produce 20 changes because Claude decided to leave off trailing commas last week when we created that file.

**⚠️ Update: I No Longer Recommend This Hook**

After publishing, a reader shared [detailed data](https://www.reddit.com/r/ClaudeAI/comments/1oivjvm/comment/nm2cxm7/) showing that file modifications trigger `<system-reminder>` notifications that can consume significant context tokens. In their case, Prettier formatting led to 160k tokens consumed in just 3 rounds due to system-reminders showing file diffs.

While the impact varies by project (large files and strict formatting rules are worst-case scenarios), I'm removing this hook from my setup. It's not a big deal to let formatting happen when you manually edit files anyway, and the potential token cost isn't worth the convenience.

If you want automatic formatting, consider running Prettier manually between sessions instead of during Claude conversations.

# Hook #4: Error Handling Reminder

This is the gentle philosophy hook I mentioned earlier:

* Analyzes edited files after Claude finishes
* Detects risky patterns (try-catch, async operations, database calls, controllers)
* Shows a gentle reminder if risky code was written
* Claude self-assesses whether error handling is needed
* No blocking, no friction, just awareness

**Example output:**

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📋 ERROR HANDLING SELF-CHECK
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    ⚠️  Backend Changes Detected
       2 file(s) edited
    
       ❓ Did you add Sentry.captureException() in catch blocks?
       ❓ Are Prisma operations wrapped in error handling?
    
       💡 Backend Best Practice:
          - All errors should be captured to Sentry
          - Controllers should extend BaseController
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# The Complete Hook Pipeline

Here's what happens on every Claude response now:

    Claude finishes responding
      ↓
    Hook 1: Prettier formatter runs → All edited files auto-formatted
      ↓
    Hook 2: Build checker runs → TypeScript errors caught immediately
      ↓
    Hook 3: Error reminder runs → Gentle self-check for error handling
      ↓
    If errors found → Claude sees them and fixes
      ↓
    If too many errors → Auto-error-resolver agent recommended
      ↓
    Result: Clean, formatted, error-free code

And the UserPromptSubmit hook ensures Claude loads relevant skills BEFORE even starting work.

**No mess left behind.** It's beautiful.

# Scripts Attached to Skills

One really cool pattern I picked up from Anthropic's official skill examples on GitHub: **attach utility scripts to skills**.

For example, my `backend-dev-guidelines` skill has a section about testing authenticated routes. Instead of just explaining how authentication works, the skill references an actual script:

    ### Testing Authenticated Routes
    
    Use the provided test-auth-route.js script:
    
    
    node scripts/test-auth-route.js http://localhost:3002/api/endpoint

The script handles all the complex authentication steps for you:

1. Gets a refresh token from Keycloak
2. Signs the token with JWT secret
3. Creates cookie header
4. Makes authenticated request

When Claude needs to test a route, it knows exactly what script to use and how to use it. No more "let me create a test script" and reinventing the wheel every time.

I'm planning to expand this pattern - attach more utility scripts to relevant skills so Claude has ready-to-use tools instead of generating them from scratch.

# Tools and Other Things

# SuperWhisper on Mac

Voice-to-text for prompting when my hands are tired from typing. Works surprisingly well, and Claude understands my rambling voice-to-text surprisingly well.

# Memory MCP

I use this less over time now that skills handle most of the "remembering patterns" work. But it's still useful for tracking project-specific decisions and architectural choices that don't belong in skills.

# BetterTouchTool

* Relative URL copy from Cursor (for sharing code references)
   * I have VSCode open to more easily find the files I’m looking for and I can double tap CAPS-LOCK, then BTT inputs the shortcut to copy relative URL, transforms the clipboard contents by prepending an ‘@’ symbol, focuses the terminal, and then pastes the file path. All in one.
* Double-tap hotkeys to quickly focus apps (CMD+CMD = Claude Code, OPT+OPT = Browser)
* Custom gestures for common actions

Honestly, the time savings on just not fumbling between apps is worth the BTT purchase alone.

# Scripts for Everything

If there's any annoying tedious task, chances are there's a script for that:

* Command-line tool to generate mock test data. Before using Claude code, it was extremely annoying to generate mock data because I would have to make a submission to a form that had about a 120 questions Just to generate one single test submission.
* Authentication testing scripts (get tokens, test routes)
* Database resetting and seeding
* Schema diff checker before migrations
* Automated backup and restore for dev database

**Pro tip:** When Claude helps you write a useful script, immediately document it in CLAUDE.md or attach it to a relevant skill. Future you will thank past you.

# Documentation (Still Important, But Evolved)

I think next to planning, documentation is almost just as important. I document everything as I go in addition to the dev docs that are created for each task or feature. From system architecture to data flow diagrams to actual developer docs and APIs, just to name a few.

**But here's what changed:** Documentation now works WITH skills, not instead of them.

**Skills contain:** Reusable patterns, best practices, how-to guides **Documentation contains:** System architecture, data flows, API references, integration points

For example:

* "How to create a controller" → **backend-dev-guidelines skill**
* "How our workflow engine works" → **Architecture documentation**
* "How to write React components" → **frontend-dev-guidelines skill**
* "How notifications flow through the system" → **Data flow diagram + notification skill**

I still have a LOT of docs (850+ markdown files), but now they're laser-focused on project-specific architecture rather than repeating general best practices that are better served by skills.

You don't necessarily have to go that crazy, but I highly recommend setting up multiple levels of documentation. Ones for broad architectural overview of specific services, wherein you'll include paths to other documentation that goes into more specifics of different parts of the architecture. It will make a major difference on Claude's ability to easily navigate your codebase.

# Prompt Tips

When you're writing out your prompt, you should try to be as specific as possible about what you are wanting as a result. Once again, you wouldn't ask a builder to come out and build you a new bathroom without at least discussing plans, right?

"You're absolutely right! Shag carpet probably is not the best idea to have in a bathroom."

Sometimes you might not know the specifics, and that's okay. If you don't ask questions, tell Claude to research and come back with several potential solutions. You could even use a specialized subagent or use any other AI chat interface to do your research. The world is your oyster. I promise you this will pay dividends because you will be able to look at the plan that Claude has produced and have a better idea if it's good, bad, or needs adjustments. Otherwise, you're just flying blind, pure vibe-coding. Then you're gonna end up in a situation where you don't even know what context to include because you don't know what files are related to the thing you're trying to fix.

**Try not to lead in your prompts** if you want honest, unbiased feedback. If you're unsure about something Claude did, ask about it in a neutral way instead of saying, "Is this good or bad?" Claude tends to tell you what it thinks you want to hear, so leading questions can skew the response. It's better to just describe the situation and ask for thoughts or alternatives. That way, you'll get a more balanced answer.

# Agents, Hooks, and Slash Commands (The Holy Trinity)

# Agents

I've built a small army of specialized agents:

**Quality Control:**

* `code-architecture-reviewer` \- Reviews code for best practices adherence
* `build-error-resolver` \- Systematically fixes TypeScript errors
* `refactor-planner` \- Creates comprehensive refactoring plans

**Testing & Debugging:**

* `auth-route-tester` \- Tests backend routes with authentication
* `auth-route-debugger` \- Debugs 401/403 errors and route issues
* `frontend-error-fixer` \- Diagnoses and fixes frontend errors

**Planning & Strategy:**

* `strategic-plan-architect` \- Creates detailed implementation plans
* `plan-reviewer` \- Reviews plans before implementation
* `documentation-architect` \- Creates/updates documentation

**Specialized:**

* `frontend-ux-designer` \- Fixes styling and UX issues
* `web-research-specialist` \- Researches issues along with many other things on the web
* `reactour-walkthrough-designer` \- Creates UI tours

The key with agents is to give them **very specific roles** and clear instructions on what to return. I learned this the hard way after creating agents that would go off and do who-knows-what and come back with "I fixed it!" without telling me what they fixed.

# Hooks (Covered Above)

The hook system is honestly what ties everything together. Without hooks:

* Skills sit unused
* Errors slip through
* Code is inconsistently formatted
* No automatic quality checks

With hooks:

* Skills auto-activate
* Zero errors left behind
* Automatic formatting
* Quality awareness built-in

# Slash Commands

I have quite a few custom slash commands, but these are the ones I use most:

**Planning & Docs:**

* `/dev-docs` \- Create comprehensive strategic plan
* `/dev-docs-update` \- Update dev docs before compaction
* `/create-dev-docs` \- Convert approved plan to dev doc files

**Quality & Review:**

* `/code-review` \- Architectural code review
* `/build-and-fix` \- Run builds and fix all errors

**Testing:**

* `/route-research-for-testing` \- Find affected routes and launch tests
* `/test-route` \- Test specific authenticated routes

The beauty of slash commands is they expand into full prompts, so you can pack a ton of context and instructions into a simple command. Way better than typing out the same instructions every time.

# Conclusion

After six months of hardcore use, here's what I've learned:

**The Essentials:**

1. **Plan everything** \- Use planning mode or strategic-plan-architect
2. **Skills + Hooks** \- Auto-activation is the only way skills actually work reliably
3. **Dev docs system** \- Prevents Claude from losing the plot
4. **Code reviews** \- Have Claude review its own work
5. **PM2 for backend** \- Makes debugging actually bearable

**The Nice-to-Haves:**

* Specialized agents for common tasks
* Slash commands for repeated workflows
* Comprehensive documentation
* Utility scripts attached to skills
* Memory MCP for decisions

And that's about all I can think of for now. Like I said, I'm just some guy, and I would love to hear tips and tricks from everybody else, as well as any criticisms. Because I'm always up for improving upon my workflow. I honestly just wanted to share what's working for me with other people since I don't really have anybody else to share this with IRL (my team is very small, and they are all very slow getting on the AI train).

If you made it this far, thanks for taking the time to read. If you have questions about any of this stuff or want more details on implementation, happy to share. The hooks and skills system especially took some trial and error to get right, but now that it's working, I can't imagine going back.

TL;DR: Built an auto-activation system for Claude Code skills using TypeScript hooks, created a dev docs workflow to prevent context loss, and implemented PM2 + automated error checking. Result: Solo rewrote 300k LOC in 6 months with consistent quality.

---

### Rank 2
**r/ClaudeAI** · score=2991 · comments=183 · upvote_ratio=0.97 · age=145d [gh: 1] [media: link: reddit.com] · [permalink](https://reddit.com/r/ClaudeAI/comments/1q2c0ne/claude_code_creator_boris_shares_his_setup_with/)

**Claude Code creator Boris shares his setup with 13 detailed steps,full details below**

I'm Boris and I created **Claude Code.** Lots of people have asked how I use Claude Code, so I wanted to show off my setup a bit.

My **setup might be surprisingly vanilla.** Claude Code works great out of the box, so I personally don't customize it much. 

**There is no one correct way to use Claude Code:** we intentionally build it in a way that you can use it, customize it and hack it however you like. Each person on the Claude Code team uses it very differently. So, here goes.

1) I run 5 Claudes in parallel in my terminal. I number my tabs 1-5, and use system notifications to know when a Claude needs input

🔗:
https://code.claude.com/docs/en/terminal-config#iterm-2-system-notifications

2) I also run 5-10 Claudes on claude.ai/code, in parallel with my local Claudes. As I **code** in my terminal, I will often hand off local sessions to web (using &), **or** manually kick off sessions in Chrome, and sometimes I will --teleport back and forth. I also start a few sessions from my phone (from the Claude iOS app) every morning and throughout the day, and check in on them later.

3) I use **Opus 4.5 with thinking** for everything. It's the best coding model I've ever used, and even though it's bigger & slower than Sonnet, since you have to **steer** it less and it's better at tool use, it is almost always faster than using a smaller model in the end.

4) Our team **shares** a single CLAUDE.md for the Claude Code repo. We check it into git, and the whole team contributes multiple times a week. Anytime we see Claude do something incorrectly we add it to the CLAUDE.md, so Claude **knows** not to do it next time.

Other teams **maintain** their own CLAUDE.md's. It is each team's job to keep theirs up to date.

5) During code review, I will **often** tag @.claude on my coworkers' PRs to add something to the CLAUDE.md as part of the PR. We use the Claude Code Github action (/install-github-action) for this. It's our version of @danshipper's Compounding Engineering

6) Most sessions **start** in Plan mode (shift+tab twice). If my goal is to write a Pull Request, I will use Plan mode, and go back and forth with Claude until I like its plan. From there, I **switch** into auto-accept edits mode and Claude can usually 1-shot it. A good plan is really important.

7) I use **slash** commands for every "inner loop" workflow that I end up doing many times a day. This saves me from repeated prompting, and makes it so Claude can use these workflows, too. Commands are checked into git and live in .claude/commands/.

**For example,** Claude and I use a /commit-push-pr slash command dozens of times every day. The command **uses** inline bash to pre-compute git status and a few other pieces of info to make the command run quickly and avoid back-and-forth with the model 

🔗 https://code.claude.com/docs/en/slash-commands#bash-command-execution

8) I use a few subagents regularly: code-simplifier simplifies the **code after** Claude is done working, verify-app has detailed instructions for testing Claude Code end to end, and so on. **Similar** to slash commands, I think of subagents as automating the most common workflows that I do for most PRs.

🔗 https://code.claude.com/docs/en/sub-agents

9) We use a **PostToolUse hook** to format Claude's code. Claude usually generates well-formatted code out of the box, and the hook handles the last 10% to avoid formatting errors in CI later.

10) I **don't use** --dangerously-skip-permissions. Instead, I use /permissions to pre-allow common bash commands that I know are safe in my environment, to **avoid** unnecessary permission prompts. Most of these are checked into .claude/settings.json and shared with the team.

11) Claude Code **uses** all my tools for me. It often searches and posts to Slack (via the MCP server), runs BigQuery queries to answer analytics questions (using bq CLI), grabs error logs from Sentry, etc. The Slack MCP configuration is checked into our .mcp.json and shared with the team.

12) **For very long-running tasks,** I will either (a) prompt Claude to verify its work with a background agent when it's done, (b) use an agent Stop hook to do that more deterministically, or (c) use the ralph-wiggum plugin (originally dreamt up by @GeoffreyHuntley). 

I will also use either --permission-mode=dontAsk or --dangerously-skip-permissions in a sandbox to avoid permission prompts for the session, so Claude can cook without being blocked on me.

🔗:
https://github.com/anthropics/claude-plugins-official/tree/main/plugins%2Fralph-wiggum

https://code.claude.com/docs/en/hooks-guide

13) **A final tip:** probably the most important thing to get great results out of Claude Code -- give Claude a way to verify its work. If Claude has that feedback loop, it will 2-3x the quality of the final result.

Claude tests **every single change** I land to claude.ai/code using the Claude Chrome extension. It opens a browser, tests the UI, and iterates until the code works and the UX feels good.

Verification looks **different** for each domain. It might be as simple as running a bash command, or running a test suite, or testing the app in a browser or phone simulator. Make sure to invest in making this rock-solid.

🔗: code.claude.com/docs/en/chrome

~> **I hope this was helpful - Boris**

**Images order:**

1) **Step_1** (Image-2)

2) **Step_2** (Image-3)

3) **Step_4** (Image-4)

4) **Step_5** (Image-5)

5) **Step_6** (Image-6)

6) **Step_7** (Image-7)

7) **Step_8** (Image-8)

8) **Step_9** (Image-9)

9) **Step_10** (Image-10)

10) **Step_11** (Image-11)

11) **Step_12** (Image-12)


**Source: Boris Cherny in X**

🔗: https://x.com/i/status/2007179832300581177

---

### Rank 3
**r/ClaudeAI** · score=1118 · comments=108 · upvote_ratio=0.95 · age=14d · [permalink](https://reddit.com/r/ClaudeAI/comments/1tbwwel/claude_code_tips_for_terminal_users_from_a_senior/)

**Claude Code tips for terminal users (from a senior dev)**

I've been using Claude Code heavily in the terminal for the past 6+ months (as a Linux user you don't get the luxury of a dedicated Claude desktop app lol). But tbh what might seem like a constraint at first, really isn't (at least from my experience). If anything, it forced me to dig deeper into what Claude Code actually offers beyond the basic chat loop. And over time, I realized I'd been barely scratching the surface of what it can do.

Here are 5 hidden commands (or at least ones I completely missed at the beginning) that transformed my daily workflow:

* **Customize your statusline with** `/statusline`: I personally like having a persistent status bar that gives me key info at a glance, and this command adds exactly that at the bottom of your terminal. You can ask Claude to put whatever you want in it (model, branch, context % etc.).
* **Run shell commands with** `!`: You can run any shell command directly from the chat by prefixing it with `!`. The output stays in the conversation, so you can follow up without copy-pasting. Press `Ctrl+B` while a `!` command is running to send (long-running) commands to the background.
* **Mention files with @:** Type `@` \+ filename to trigger path autocomplete. This is way faster than letting Claude wander around your repo looking for the right file.
* **Expand your working context with** `/add-dir`: Add another directory to the session. Perfect for projects split across multiple repos.
* **Start a side conversation with** `/btw`: Ask a quick question without interrupting Claude's current task. For longer side discussions, you can use `/branch` to spin off a new session instead.

Tbh none of this is anything super fancy. But still, these small things have removed a lot of friction for me. Which commands are you guys using?

---

### Rank 4
**r/ClaudeAI** · score=1005 · comments=133 · upvote_ratio=0.97 · age=41d · [permalink](https://reddit.com/r/ClaudeAI/comments/1sn27yu/claude_code_workflow_tips_after_6_months_of_daily/)

**Claude Code workflow tips after 6 months of daily use (from a senior dev)**

I’ve been using Claude Code daily for months now (I’m a senior full-stack dev). Here’s the workflow that's made me genuinely productive after a lot of trial and error.

The basics that changed how I work:

* **Use "plan" mode for anything complex.** Before Claude writes a single line, I let it lay out its approach. This saves me a lot of back-and-forth.
* **Only ask for the first step.** If you say "implement the whole feature", it will go off the rails. That's why I usually just ask for step one and review it before asking for step two. Tedious but worth it.
* **Use the preview.** Sounds obvious but a lot of people skip it.
* **Don't fix bugs yourself, let Claude fix them.** I know it's tempting to just patch it quickly, but if you fix it yourself, Claude doesn't learn the context. I let Claude correct its own mistakes so it builds a better mental model of my codebase.
* **Run /simplify before doing a review.** Claude tends to over-engineer. That's why I let it clean up first.
* **Do a retro at the end of each session.** I regularly ask Claude "what did you learn during this session?" and save the output. It's a great way to build up institutional knowledge.

What are your Claude Code workflows?

---

### Rank 5
**r/ClaudeAI** · score=573 · comments=442 · upvote_ratio=0.83 · age=143d · [permalink](https://reddit.com/r/ClaudeAI/comments/1q3t579/i_spent_2000_hours_coding_with_llms_in_2025_here/)

**I Spent 2000 Hours Coding With LLMs in 2025. Here are my Favorite Claude Code Usage Patterns**

Contrary to popular belief, LLM assisted coding is an unbelievably difficult skill to master.

Core philosophy: Any issue in LLM generated code is solely due to YOU. Errors are traceable to improper prompting or improper context engineering. Context rot (and lost in the middle) impacts the quality of output heavily, and does so very quickly.

Here are the patterns that actually moved the needle for me. I guarantee you haven't heard of at least one:

1. **Error Logging System** \- Reconstructing the input-output loop that agentic coding hides from you. Log failures with the exact triggering prompt, categorize them, ask "what did I do wrong." Patterns emerge.
2. **/Commands as Lightweight Local Apps** \- Slash commands are secretly one of the most powerful parts of Claude Code. I think of them as Claude as a Service, workflows with the power of a SaaS but way quicker to build.
3. **Hooks for Deterministic Safety** \- dangerously-skip-permissions + hooks that prevent dangerous actions = flow state without fear.
4. **Context Hygiene** \- Disable autocompact. Add a status line mentioning the % of context used. Compaction is now done when and how YOU choose. Double-escape time travel is the most underutilized feature in Claude Code.
5. **Subagent Control** \- Claude Code consistently spawns Sonnet/Haiku subagents even for knowledge tasks. Add "Always launch opus subagents" to your global CLAUDE.md. Use subagents way more than you think for big projects. Orchestrator + Subagents >> Claude Code vanilla.
6. **The Reprompter System** \- Voice dictation → clarifying questions → structured prompt with XML tags. Prompting at high quality without the friction of typing.

I wrote up a 16 page google doc with more tips and details, exact slash commands, code for a subagent monitoring dashboard, and a quick reference table. Comment 'interested' if you want it.

---

## r/ClaudeCode (top 5 by Reddit relevance)

### Rank 1
**r/ClaudeCode** · score=1980 · comments=119 · upvote_ratio=0.99 · age=91d [media: image] · [permalink](https://reddit.com/r/ClaudeCode/comments/1revj4g/claude_code_cheatsheet/)

**Claude Code Cheatsheet**

I find this quite useful, so perhaps it can help other people too. 

---

### Rank 2
**r/ClaudeCode** · score=866 · comments=104 · upvote_ratio=0.99 · age=211d [gh: 1] · [permalink](https://reddit.com/r/ClaudeCode/comments/1oivs81/claude_code_is_a_beast_tips_from_6_months_of/)

**Claude Code is a Beast – Tips from 6 Months of Hardcore Use**

Edit: Many of you are asking for a repo so I will make an effort to get one up in the next couple days. All of this is a part of a work project at the moment, so I have to take some time to copy everything into a fresh project and scrub any identifying info. I will post the link here when it's up. You can also follow me and I will post it on my profile so you get notified. Thank you all for the kind comments. I'm happy to share this info with others since I don't get much chance to do so in my day-to-day.

Edit (final?): I bit the bullet and spent the afternoon getting a github repo up for you guys. Just made a post with some additional info [here](https://www.reddit.com/r/ClaudeAI/comments/1ojqxbg/claude_code_is_a_beast_examples_repo_by_popular/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button) or you can go straight to the source:

**🎯 Repository:** [https://github.com/diet103/claude-code-infrastructure-showcase](https://github.com/diet103/claude-code-infrastructure-showcase)

*Quick tip from a fellow lazy person: You can throw this book of a post into one of the many text-to-speech AI services like* [*ElevenLabs Reader*](https://elevenlabs.io/text-reader) *or* [*Natural Reader*](https://www.naturalreaders.com/online/) *and have it read the post for you* :)

# Disclaimer

I made a post about six months ago sharing my experience after a week of hardcore use with Claude Code. It's now been about six months of hardcore use, and I would like to share some more tips, tricks, and word vomit with you all. I may have went a little overboard here so strap in, grab a coffee, sit on the toilet or whatever it is you do when doom-scrolling reddit.

I want to start the post off with a disclaimer: all the content within this post is merely me sharing what setup is working best for me currently and should not be taken as gospel or the only correct way to do things. It's meant to hopefully inspire you to improve your setup and workflows with AI agentic coding. I'm just a guy, and this is just like, my opinion, man.

Also, I'm on the 20x Max plan, so your mileage may vary. And if you're looking for vibe-coding tips, you should look elsewhere. If you want the best out of CC, then you should be working together with it: planning, reviewing, iterating, exploring different approaches, etc.

# Quick Overview

After 6 months of pushing Claude Code to its limits (solo rewriting 300k LOC), here's the system I built:

* Skills that actually auto-activate when needed
* Dev docs workflow that prevents Claude from losing the plot
* PM2 + hooks for zero-errors-left-behind
* Army of specialized agents for reviews, testing, and planning Let's get into it.

# Background

I'm a software engineer who has been working on production web apps for the last seven years or so. And I have fully embraced the wave of AI with open arms. I'm not too worried about AI taking my job anytime soon, as it is a tool that I use to leverage my capabilities. In doing so, I have been building MANY new features and coming up with all sorts of new proposal presentations put together with Claude and GPT-5 Thinking to integrate new AI systems into our production apps. Projects I would have never dreamt of having the time to even consider before integrating AI into my workflow. And with all that, I'm giving myself a good deal of job security and have become the AI guru at my job since everyone else is about a year or so behind on how they're integrating AI into their day-to-day.

With my newfound confidence, I proposed a pretty large redesign/refactor of one of our web apps used as an internal tool at work. This was a pretty rough college student-made project that was forked off another project developed by me as an intern (created about 7 years ago and forked 4 years ago). This may have been a bit overly ambitious of me since, to sell it to the stakeholders, I agreed to finish a top-down redesign of this fairly decent-sized project (\~100k LOC) in a matter of two to three months...all by myself. I knew going in that I was going to have to put in extra hours to get this done, even with the help of CC. But deep down, I know it's going to be a hit, automating several manual processes and saving a lot of time for a lot of people at the company.

It's now six months later... yeah, I probably should not have agreed to this timeline. I have tested the limits of both Claude as well as my own sanity trying to get this thing done. I completely scrapped the old frontend, as everything was seriously outdated and I wanted to play with the latest and greatest. I'm talkin' React 16 JS → React 19 TypeScript, React Query v2 → TanStack Query v5, React Router v4 w/ hashrouter → TanStack Router w/ file-based routing, Material UI v4 → MUI v7, all with strict adherence to best practices. The project is now at \~300-400k LOC and my life expectancy \~5 years shorter. It's finally ready to put up for testing, and I am incredibly happy with how things have turned out.

This used to be a project with insurmountable tech debt, ZERO test coverage, HORRIBLE developer experience (testing things was an absolute nightmare), and all sorts of jank going on. I addressed all of those issues with decent test coverage, manageable tech debt, and implemented a command-line tool for generating test data as well as a dev mode to test different features on the frontend. During this time, I have gotten to know CC's abilities and what to expect out of it.

# A Note on Quality and Consistency

I've noticed a recurring theme in forums and discussions - people experiencing frustration with usage limits and concerns about output quality declining over time. I want to be clear up front: I'm not here to dismiss those experiences or claim it's simply a matter of "doing it wrong." Everyone's use cases and contexts are different, and valid concerns deserve to be heard.

That said, I want to share what's been working for me. In my experience, CC's output has actually improved significantly over the last couple of months, and I believe that's largely due to the workflow I've been constantly refining. My hope is that if you take even a small bit of inspiration from my system and integrate it into your CC workflow, you'll give it a better chance at producing quality output that you're happy with.

Now, let's be real - there are absolutely times when Claude completely misses the mark and produces suboptimal code. This can happen for various reasons. First, AI models are stochastic, meaning you can get widely varying outputs from the same input. Sometimes the randomness just doesn't go your way, and you get an output that's legitimately poor quality through no fault of your own. Other times, it's about how the prompt is structured. There can be significant differences in outputs given slightly different wording because the model takes things quite literally. If you misword or phrase something ambiguously, it can lead to vastly inferior results.

# Sometimes You Just Need to Step In

Look, AI is incredible, but it's not magic. There are certain problems where pattern recognition and human intuition just win. If you've spent 30 minutes watching Claude struggle with something that you could fix in 2 minutes, just fix it yourself. No shame in that. Think of it like teaching someone to ride a bike - sometimes you just need to steady the handlebars for a second before letting go again.

I've seen this especially with logic puzzles or problems that require real-world common sense. AI can brute-force a lot of things, but sometimes a human just "gets it" faster. Don't let stubbornness or some misguided sense of "but the AI should do everything" waste your time. Step in, fix the issue, and keep moving.

I've had my fair share of terrible prompting, which usually happens towards the end of the day where I'm getting lazy and I'm not putting that much effort into my prompts. And the results really show. So next time you are having these kinds of issues where you think the output is way worse these days because you think Anthropic shadow-nerfed Claude, I encourage you to take a step back and reflect on how you are prompting.

**Re-prompt often.** You can hit double-esc to bring up your previous prompts and select one to branch from. You'd be amazed how often you can get way better results armed with the knowledge of what you don't want when giving the same prompt. All that to say, there can be many reasons why the output quality seems to be worse, and it's good to self-reflect and consider what you can do to give it the best possible chance to get the output you want.

As some wise dude somewhere probably said, "Ask not what Claude can do for you, ask what context you can give to Claude" \~ Wise Dude

Alright, I'm going to step down from my soapbox now and get on to the good stuff.

# My System

I've implemented a lot changes to my workflow as it relates to CC over the last 6 months, and the results have been pretty great, IMO.

# Skills Auto-Activation System (Game Changer!)

This one deserves its own section because it completely transformed how I work with Claude Code.

# The Problem

So Anthropic releases this Skills feature, and I'm thinking "this looks awesome!" The idea of having these portable, reusable guidelines that Claude can reference sounded perfect for maintaining consistency across my massive codebase. I spent a good chunk of time with Claude writing up comprehensive skills for frontend development, backend development, database operations, workflow management, etc. We're talking thousands of lines of best practices, patterns, and examples.

And then... nothing. Claude just wouldn't use them. I'd literally use the exact keywords from the skill descriptions. Nothing. I'd work on files that should trigger the skills. Nothing. It was incredibly frustrating because I could see the potential, but the skills just sat there like expensive decorations.

# The "Aha!" Moment

That's when I had the idea of using **hooks**. If Claude won't automatically use skills, what if I built a system that MAKES it check for relevant skills before doing anything?

So I dove into Claude Code's hook system and built a multi-layered auto-activation architecture with TypeScript hooks. And it actually works!

# How It Works

I created two main hooks:

**1. UserPromptSubmit Hook** (runs BEFORE Claude sees your message):

* Analyzes your prompt for keywords and intent patterns
* Checks which skills might be relevant
* Injects a formatted reminder into Claude's context
* Now when I ask "how does the layout system work?" Claude sees a big "🎯 SKILL ACTIVATION CHECK - Use project-catalog-developer skill" (project catalog is a large complex data grid based feature on my front end) before even reading my question

**2. Stop Event Hook** (runs AFTER Claude finishes responding):

* Analyzes which files were edited
* Checks for risky patterns (try-catch blocks, database operations, async functions)
* Displays a gentle self-check reminder
* "Did you add error handling? Are Prisma operations using the repository pattern?"
* Non-blocking, just keeps Claude aware without being annoying

# skill-rules.json Configuration

I created a central configuration file that defines every skill with:

* **Keywords**: Explicit topic matches ("layout", "workflow", "database")
* **Intent patterns**: Regex to catch actions ("(create|add).\*?(feature|route)")
* **File path triggers**: Activates based on what file you're editing
* **Content triggers**: Activates if file contains specific patterns (Prisma imports, controllers, etc.)

Example snippet:

    {
      "backend-dev-guidelines": {
        "type": "domain",
        "enforcement": "suggest",
        "priority": "high",
        "promptTriggers": {
          "keywords": ["backend", "controller", "service", "API", "endpoint"],
          "intentPatterns": [
            "(create|add).*?(route|endpoint|controller)",
            "(how to|best practice).*?(backend|API)"
          ]
        },
        "fileTriggers": {
          "pathPatterns": ["backend/src/**/*.ts"],
          "contentPatterns": ["router\\.", "export.*Controller"]
        }
      }
    }

# The Results

Now when I work on backend code, Claude automatically:

1. Sees the skill suggestion before reading my prompt
2. Loads the relevant guidelines
3. Actually follows the patterns consistently
4. Self-checks at the end via gentle reminders

**The difference is night and day.** No more inconsistent code. No more "wait, Claude used the old pattern again." No more manually telling it to check the guidelines every single time.

# Following Anthropic's Best Practices (The Hard Way)

After getting the auto-activation working, I dove deeper and found Anthropic's official best practices docs. Turns out I was doing it wrong because they recommend keeping the main SKILL.md file **under 500 lines** and using progressive disclosure with resource files.

Whoops. My frontend-dev-guidelines skill was 1,500+ lines. And I had a couple other skills over 1,000 lines. These monolithic files were defeating the whole purpose of skills (loading only what you need).

So I restructured everything:

* **frontend-dev-guidelines**: 398-line main file + 10 resource files
* **backend-dev-guidelines**: 304-line main file + 11 resource files

Now Claude loads the lightweight main file initially, and only pulls in detailed resource files when actually needed. Token efficiency improved 40-60% for most queries.

# Skills I've Created

Here's my current skill lineup:

**Guidelines & Best Practices:**

* `backend-dev-guidelines` \- Routes → Controllers → Services → Repositories
* `frontend-dev-guidelines` \- React 19, MUI v7, TanStack Query/Router patterns
* `skill-developer` \- Meta-skill for creating more skills

**Domain-Specific:**

* `workflow-developer` \- Complex workflow engine patterns
* `notification-developer` \- Email/notification system
* `database-verification` \- Prevent column name errors (this one is a guardrail that actually blocks edits!)
* `project-catalog-developer` \- DataGrid layout system

All of these automatically activate based on what I'm working on. It's like having a senior dev who actually remembers all the patterns looking over Claude's shoulder.

# Why This Matters

Before skills + hooks:

* Claude would use old patterns even though I documented new ones
* Had to manually tell Claude to check BEST\_PRACTICES.md every time
* Inconsistent code across the 300k+ LOC codebase
* Spent too much time fixing Claude's "creative interpretations"

After skills + hooks:

* Consistent patterns automatically enforced
* Claude self-corrects before I even see the code
* Can trust that guidelines are being followed
* Way less time spent on reviews and fixes

If you're working on a large codebase with established patterns, I cannot recommend this system enough. The initial setup took a couple of days to get right, but it's paid for itself ten times over.

# CLAUDE.md and Documentation Evolution

In a post I wrote 6 months ago, I had a section about rules being your best friend, which I still stand by. But my CLAUDE.md file was quickly getting out of hand and was trying to do too much. I also had this massive BEST\_PRACTICES.md file (1,400+ lines) that Claude would sometimes read and sometimes completely ignore.

So I took an afternoon with Claude to consolidate and reorganize everything into a new system. Here's what changed:

# What Moved to Skills

Previously, BEST\_PRACTICES.md contained:

* TypeScript standards
* React patterns (hooks, components, suspense)
* Backend API patterns (routes, controllers, services)
* Error handling (Sentry integration)
* Database patterns (Prisma usage)
* Testing guidelines
* Performance optimization

**All of that is now in skills** with the auto-activation hook ensuring Claude actually uses them. No more hoping Claude remembers to check BEST\_PRACTICES.md.

# What Stayed in CLAUDE.md

Now CLAUDE.md is laser-focused on **project-specific info** (only \~200 lines):

* Quick commands (`pnpm pm2:start`, `pnpm build`, etc.)
* Service-specific configuration
* Task management workflow (dev docs system)
* Testing authenticated routes
* Workflow dry-run mode
* Browser tools configuration

# The New Structure

    Root CLAUDE.md (100 lines)
    ├── Critical universal rules
    ├── Points to repo-specific claude.md files
    └── References skills for detailed guidelines
    
    Each Repo's claude.md (50-100 lines)
    ├── Quick Start section pointing to:
    │   ├── PROJECT_KNOWLEDGE.md - Architecture & integration
    │   ├── TROUBLESHOOTING.md - Common issues
    │   └── Auto-generated API docs
    └── Repo-specific quirks and commands

**The magic:** Skills handle all the "how to write code" guidelines, and CLAUDE.md handles "how this specific project works." Separation of concerns for the win.

# Dev Docs System

This system, out of everything (besides skills), I think has made the most impact on the results I'm getting out of CC. Claude is like an extremely confident junior dev with extreme amnesia, losing track of what they're doing easily. This system is aimed at solving those shortcomings.

The dev docs section from my CLAUDE.md:

    ### Starting Large Tasks
    
    When exiting plan mode with an accepted plan: 1.**Create Task Directory**:
    mkdir -p ~/git/project/dev/active/[task-name]/
    
    2.**Create Documents**:
    
    - `[task-name]-plan.md` - The accepted plan
    - `[task-name]-context.md` - Key files, decisions
    - `[task-name]-tasks.md` - Checklist of work
    
    3.**Update Regularly**: Mark tasks complete immediately
    
    ### Continuing Tasks
    
    - Check `/dev/active/` for existing tasks
    - Read all three files before proceeding
    - Update "Last Updated" timestamps

These are documents that always get created for every feature or large task. Before using this system, I had many times when I all of a sudden realized that Claude had lost the plot and we were no longer implementing what we had planned out 30 minutes earlier because we went off on some tangent for whatever reason.

# My Planning Process

My process starts with planning. **Planning is king**. If you aren't at a minimum using planning mode before asking Claude to implement something, you're gonna have a bad time, mmm'kay. You wouldn't have a builder come to your house and start slapping on an addition without having him draw things up first.

When I start planning a feature, I put it into planning mode, even though I will eventually have Claude write the plan down in a markdown file. I'm not sure putting it into planning mode necessary, but to me, it feels like planning mode gets better results doing the research on your codebase and getting all the correct context to be able to put together a plan.

I created a `strategic-plan-architect` subagent that's basically a planning beast. It:

* Gathers context efficiently
* Analyzes project structure
* Creates comprehensive structured plans with executive summary, phases, tasks, risks, success metrics, timelines
* Generates three files automatically: plan, context, and tasks checklist

But I find it really annoying that you can't see the agent's output, and even more annoying is if you say no to the plan, it just kills the agent instead of continuing to plan. So I also created a custom slash command (`/dev-docs`) with the same prompt to use on the main CC instance.

Once Claude spits out that beautiful plan, I take time to review it thoroughly. **This step is really important.** Take time to understand it, and you'd be surprised at how often you catch silly mistakes or Claude misunderstanding a very vital part of the request or task.

More often than not, I'll be at 15% context left or less after exiting plan mode. But that's okay because we're going to put everything we need to start fresh into our dev docs. Claude usually likes to just jump in guns blazing, so I immediately slap the ESC key to interrupt and run my `/dev-docs` slash command. The command takes the approved plan and creates all three files, sometimes doing a bit more research to fill in gaps if there's enough context left.

And once I'm done with that, I'm pretty much set to have Claude fully implement the feature without getting lost or losing track of what it was doing, even through an auto-compaction. I just make sure to remind Claude every once in a while to update the tasks as well as the context file with any relevant context. And once I'm running low on context in the current session, I just run my slash command `/update-dev-docs`. Claude will note any relevant context (with next steps) as well as mark any completed tasks or add new tasks before I compact the conversation. And all I need to say is "continue" in the new session.

During implementation, depending on the size of the feature or task, I will specifically tell Claude to only implement one or two sections at a time. That way, I'm getting the chance to go in and review the code in between each set of tasks. And periodically, I have a subagent also reviewing the changes so I can catch big mistakes early on. If you aren't having Claude review its own code, then I highly recommend it because it saved me a lot of headaches catching critical errors, missing implementations, inconsistent code, and security flaws.

# PM2 Process Management (Backend Debugging Game Changer)

This one's a relatively recent addition, but it's made debugging backend issues so much easier.

# The Problem

My project has seven backend microservices running simultaneously. The issue was that Claude didn't have access to view the logs while services were running. I couldn't just ask "what's going wrong with the email service?" - Claude couldn't see the logs without me manually copying and pasting them into chat.

# The Intermediate Solution

For a while, I had each service write its output to a timestamped log file using a `devLog` script. This worked... okay. Claude could read the log files, but it was clunky. Logs weren't real-time, services wouldn't auto-restart on crashes, and managing everything was a pain.

# The Real Solution: PM2

Then I discovered PM2, and it was a game changer. I configured all my backend services to run via PM2 with a single command: `pnpm pm2:start`

**What this gives me:**

* Each service runs as a managed process with its own log file
* **Claude can easily read individual service logs in real-time**
* Automatic restarts on crashes
* Real-time monitoring with `pm2 logs`
* Memory/CPU monitoring with `pm2 monit`
* Easy service management (`pm2 restart email`, `pm2 stop all`, etc.)

**PM2 Configuration:**

    // ecosystem.config.jsmodule.exports = {
      apps: [
        {
          name: 'form-service',
          script: 'npm',
          args: 'start',
          cwd: './form',
          error_file: './form/logs/error.log',
          out_file: './form/logs/out.log',
        },
    // ... 6 more services
      ]
    };

**Before PM2:**

    Me: "The email service is throwing errors"
    Me: [Manually finds and copies logs]
    Me: [Pastes into chat]
    Claude: "Let me analyze this..."

**The debugging workflow now:**

    Me: "The email service is throwing errors"
    Claude: [Runs] pm2 logs email --lines 200
    Claude: [Reads the logs] "I see the issue - database connection timeout..."
    Claude: [Runs] pm2 restart email
    Claude: "Restarted the service, monitoring for errors..."

Night and day difference. Claude can autonomously debug issues now without me being a human log-fetching service.

**One caveat:** Hot reload doesn't work with PM2, so I still run the frontend separately with `pnpm dev`. But for backend services that don't need hot reload as often, PM2 is incredible.

# Hooks System (#NoMessLeftBehind)

The project I'm working on is multi-root and has about eight different repos in the root project directory. One for the frontend and seven microservices and utilities for the backend. I'm constantly bouncing around making changes in a couple of repos at a time depending on the feature.

And one thing that would annoy me to no end is when Claude forgets to run the build command in whatever repo it's editing to catch errors. And it will just leave a dozen or so TypeScript errors without me catching it. Then a couple of hours later I see Claude running a build script like a good boy and I see the output: "There are several TypeScript errors, but they are unrelated, so we're all good here!"

No, we are not good, Claude.

# Hook #1: File Edit Tracker

First, I created a **post-tool-use hook** that runs after every Edit/Write/MultiEdit operation. It logs:

* Which files were edited
* What repo they belong to
* Timestamps

Initially, I made it run builds immediately after each edit, but that was stupidly inefficient. Claude makes edits that break things all the time before quickly fixing them.

# Hook #2: Build Checker

Then I added a **Stop hook** that runs when Claude finishes responding. It:

1. Reads the edit logs to find which repos were modified
2. Runs build scripts on each affected repo
3. Checks for TypeScript errors
4. If < 5 errors: Shows them to Claude
5. If ≥ 5 errors: Recommends launching auto-error-resolver agent
6. Logs everything for debugging

Since implementing this system, I've not had a single instance where Claude has left errors in the code for me to find later. The hook catches them immediately, and Claude fixes them before moving on.

#### Hook #3: Prettier Formatter

This one's simple but effective. After Claude finishes responding, automatically format all edited files with Prettier using the appropriate `.prettierrc` config for that repo.

No more going into to manually edit a file just to have prettier run and produce 20 changes because Claude decided to leave off trailing commas last week when we created that file.

**⚠️ Update: I No Longer Recommend This Hook**

After publishing, a reader shared [detailed data](https://www.reddit.com/r/ClaudeAI/comments/1oivjvm/comment/nm2cxm7/) showing that file modifications trigger `<system-reminder>` notifications that can consume significant context tokens. In their case, Prettier formatting led to 160k tokens consumed in just 3 rounds due to system-reminders showing file diffs.

While the impact varies by project (large files and strict formatting rules are worst-case scenarios), I'm removing this hook from my setup. It's not a big deal to let formatting happen when you manually edit files anyway, and the potential token cost isn't worth the convenience.

If you want automatic formatting, consider running Prettier manually between sessions instead of during Claude conversations.

# Hook #4: Error Handling Reminder

This is the gentle philosophy hook I mentioned earlier:

* Analyzes edited files after Claude finishes
* Detects risky patterns (try-catch, async operations, database calls, controllers)
* Shows a gentle reminder if risky code was written
* Claude self-assesses whether error handling is needed
* No blocking, no friction, just awareness

**Example output:**

    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    📋 ERROR HANDLING SELF-CHECK
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    ⚠️  Backend Changes Detected
       2 file(s) edited
    
       ❓ Did you add Sentry.captureException() in catch blocks?
       ❓ Are Prisma operations wrapped in error handling?
    
       💡 Backend Best Practice:
          - All errors should be captured to Sentry
          - Controllers should extend BaseController
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# The Complete Hook Pipeline

Here's what happens on every Claude response now:

    Claude finishes responding
      ↓
    Hook 1: Prettier formatter runs → All edited files auto-formatted
      ↓
    Hook 2: Build checker runs → TypeScript errors caught immediately
      ↓
    Hook 3: Error reminder runs → Gentle self-check for error handling
      ↓
    If errors found → Claude sees them and fixes
      ↓
    If too many errors → Auto-error-resolver agent recommended
      ↓
    Result: Clean, formatted, error-free code

And the UserPromptSubmit hook ensures Claude loads relevant skills BEFORE even starting work.

**No mess left behind.** It's beautiful.

# Scripts Attached to Skills

One really cool pattern I picked up from Anthropic's official skill examples on GitHub: **attach utility scripts to skills**.

For example, my `backend-dev-guidelines` skill has a section about testing authenticated routes. Instead of just explaining how authentication works, the skill references an actual script:

    ### Testing Authenticated Routes
    
    Use the provided test-auth-route.js script:
    
    
    `node scripts/test-auth-route.js http://localhost:3002/api/endpoint`

The script handles all the complex authentication steps for you:

1. Gets a refresh token from Keycloak
2. Signs the token with JWT secret
3. Creates cookie header
4. Makes authenticated request

When Claude needs to test a route, it knows exactly what script to use and how to use it. No more "let me create a test script" and reinventing the wheel every time.

I'm planning to expand this pattern - attach more utility scripts to relevant skills so Claude has ready-to-use tools instead of generating them from scratch.

# Tools and Other Things

# SuperWhisper on Mac

Voice-to-text for prompting when my hands are tired from typing. Works surprisingly well, and Claude understands my rambling voice-to-text surprisingly well.

# Memory MCP

I use this less over time now that skills handle most of the "remembering patterns" work. But it's still useful for tracking project-specific decisions and architectural choices that don't belong in skills.

# BetterTouchTool

* Relative URL copy from Cursor (for sharing code references)
   * I have VSCode open to more easily find the files I’m looking for and I can double tap CAPS-LOCK, then BTT inputs the shortcut to copy relative URL, transforms the clipboard contents by prepending an ‘@’ symbol, focuses the terminal, and then pastes the file path. All in one.
* Double-tap hotkeys to quickly focus apps (CMD+CMD = Claude Code, OPT+OPT = Browser)
* Custom gestures for common actions

Honestly, the time savings on just not fumbling between apps is worth the BTT purchase alone.

# Scripts for Everything

If there's any annoying tedious task, chances are there's a script for that:

* Command-line tool to generate mock test data. Before using Claude code, it was extremely annoying to generate mock data because I would have to make a submission to a form that had about a 120 questions Just to generate one single test submission.
* Authentication testing scripts (get tokens, test routes)
* Database resetting and seeding
* Schema diff checker before migrations
* Automated backup and restore for dev database

**Pro tip:** When Claude helps you write a useful script, immediately document it in CLAUDE.md or attach it to a relevant skill. Future you will thank past you.

# Documentation (Still Important, But Evolved)

I think next to planning, documentation is almost just as important. I document everything as I go in addition to the dev docs that are created for each task or feature. From system architecture to data flow diagrams to actual developer docs and APIs, just to name a few.

**But here's what changed:** Documentation now works WITH skills, not instead of them.

**Skills contain:** Reusable patterns, best practices, how-to guides **Documentation contains:** System architecture, data flows, API references, integration points

For example:

* "How to create a controller" → **backend-dev-guidelines skill**
* "How our workflow engine works" → **Architecture documentation**
* "How to write React components" → **frontend-dev-guidelines skill**
* "How notifications flow through the system" → **Data flow diagram + notification skill**

I still have a LOT of docs (850+ markdown files), but now they're laser-focused on project-specific architecture rather than repeating general best practices that are better served by skills.

You don't necessarily have to go that crazy, but I highly recommend setting up multiple levels of documentation. Ones for broad architectural overview of specific services, wherein you'll include paths to other documentation that goes into more specifics of different parts of the architecture. It will make a major difference on Claude's ability to easily navigate your codebase.

# Prompt Tips

When you're writing out your prompt, you should try to be as specific as possible about what you are wanting as a result. Once again, you wouldn't ask a builder to come out and build you a new bathroom without at least discussing plans, right?

"You're absolutely right! Shag carpet probably is not the best idea to have in a bathroom."

Sometimes you might not know the specifics, and that's okay. If you don't ask questions, tell Claude to research and come back with several potential solutions. You could even use a specialized subagent or use any other AI chat interface to do your research. The world is your oyster. I promise you this will pay dividends because you will be able to look at the plan that Claude has produced and have a better idea if it's good, bad, or needs adjustments. Otherwise, you're just flying blind, pure vibe-coding. Then you're gonna end up in a situation where you don't even know what context to include because you don't know what files are related to the thing you're trying to fix.

**Try not to lead in your prompts** if you want honest, unbiased feedback. If you're unsure about something Claude did, ask about it in a neutral way instead of saying, "Is this good or bad?" Claude tends to tell you what it thinks you want to hear, so leading questions can skew the response. It's better to just describe the situation and ask for thoughts or alternatives. That way, you'll get a more balanced answer.

# Agents, Hooks, and Slash Commands (The Holy Trinity)

# Agents

I've built a small army of specialized agents:

**Quality Control:**

* `code-architecture-reviewer` \- Reviews code for best practices adherence
* `build-error-resolver` \- Systematically fixes TypeScript errors
* `refactor-planner` \- Creates comprehensive refactoring plans

**Testing & Debugging:**

* `auth-route-tester` \- Tests backend routes with authentication
* `auth-route-debugger` \- Debugs 401/403 errors and route issues
* `frontend-error-fixer` \- Diagnoses and fixes frontend errors

**Planning & Strategy:**

* `strategic-plan-architect` \- Creates detailed implementation plans
* `plan-reviewer` \- Reviews plans before implementation
* `documentation-architect` \- Creates/updates documentation

**Specialized:**

* `frontend-ux-designer` \- Fixes styling and UX issues
* `web-research-specialist` \- Researches issues along with many other things on the web
* `reactour-walkthrough-designer` \- Creates UI tours

The key with agents is to give them **very specific roles** and clear instructions on what to return. I learned this the hard way after creating agents that would go off and do who-knows-what and come back with "I fixed it!" without telling me what they fixed.

# Hooks (Covered Above)

The hook system is honestly what ties everything together. Without hooks:

* Skills sit unused
* Errors slip through
* Code is inconsistently formatted
* No automatic quality checks

With hooks:

* Skills auto-activate
* Zero errors left behind
* Automatic formatting
* Quality awareness built-in

# Slash Commands

I have quite a few custom slash commands, but these are the ones I use most:

**Planning & Docs:**

* `/dev-docs` \- Create comprehensive strategic plan
* `/dev-docs-update` \- Update dev docs before compaction
* `/create-dev-docs` \- Convert approved plan to dev doc files

**Quality & Review:**

* `/code-review` \- Architectural code review
* `/build-and-fix` \- Run builds and fix all errors

**Testing:**

* `/route-research-for-testing` \- Find affected routes and launch tests
* `/test-route` \- Test specific authenticated routes

The beauty of slash commands is they expand into full prompts, so you can pack a ton of context and instructions into a simple command. Way better than typing out the same instructions every time.

# Conclusion

After six months of hardcore use, here's what I've learned:

**The Essentials:**

1. **Plan everything** \- Use planning mode or strategic-plan-architect
2. **Skills + Hooks** \- Auto-activation is the only way skills actually work reliably
3. **Dev docs system** \- Prevents Claude from losing the plot
4. **Code reviews** \- Have Claude review its own work
5. **PM2 for backend** \- Makes debugging actually bearable

**The Nice-to-Haves:**

* Specialized agents for common tasks
* Slash commands for repeated workflows
* Comprehensive documentation
* Utility scripts attached to skills
* Memory MCP for decisions

And that's about all I can think of for now. Like I said, I'm just some guy, and I would love to hear tips and tricks from everybody else, as well as any criticisms. Because I'm always up for improving upon my workflow. I honestly just wanted to share what's working for me with other people since I don't really have anybody else to share this with IRL (my team is very small, and they are all very slow getting on the AI train).

If you made it this far, thanks for taking the time to read. If you have questions about any of this stuff or want more details on implementation, happy to share. The hooks and skills system especially took some trial and error to get right, but now that it's working, I can't imagine going back.

TL;DR: Built an auto-activation system for Claude Code skills using TypeScript hooks, created a dev docs workflow to prevent context loss, and implemented PM2 + automated error checking. Result: Solo rewrote 300k LOC in 6 months with consistent quality.

---

### Rank 3
**r/ClaudeCode** · score=305 · comments=98 · upvote_ratio=0.94 · age=88d [gh: 2] [media: self+attached] · [permalink](https://reddit.com/r/ClaudeCode/comments/1rhabpt/i_stopped_letting_claude_code_guess_how_my_app/)

**I stopped letting Claude Code guess how my app works. Now it reads the manual first. The difference is night and day.**

https://preview.redd.it/k84xqy7n5amg1.jpg?width=2752&format=pjpg&auto=webp&s=fe121b52b3a9b566471e5805128db3339f941d97

If you've followed the Claude Code Mastery guides ([V1-V5](https://github.com/TheDecipherist/claude-code-mastery)) or used the [starter kit](https://github.com/TheDecipherist/claude-code-mastery-project-starter-kit), you already have the foundation: [CLAUDE.md](http://CLAUDE.md) rules that enforce TypeScript and quality gates, hooks that block secrets and lint on save, agents that delegate reviews and testing, slash commands that scaffold endpoints and run E2E tests.

That infrastructure solves the "Claude doing dumb things" problem. But it doesn't solve the "Claude guessing how your app works" problem.

I'm building a platform with \~200 API routes and 56 dashboard pages. Even with a solid [CLAUDE.md](http://CLAUDE.md), hooks, and the full starter kit wired in -- Claude still had to grep through my codebase every time, guess at how features connect, and produce code that was structurally correct but behaviorally wrong. It would create an endpoint that deletes a record but doesn't check for dependencies. Build a form that submits but doesn't match the API's validation rules. Add a feature but not gate it behind the edition system.

**The missing layer: a documentation handbook.**

**What I Built**

A `documentation/` directory with 52 markdown files -- one per feature. Each follows the same template:

* **Data model** \-- every field, type, indexes
* **API endpoints** \-- request/response shapes, validation, error cases, curl examples
* **Dashboard elements** \-- every button, form, tab, toggle and what API it calls
* **Business rules** \-- scoping, cascading deletes, state transitions, resource limits
* **Edge cases** \-- empty data, concurrent updates, missing dependencies

The quality bar: a fresh Claude instance reads ONLY the doc and implements correctly without touching source code.

**The Workflow**

    1. DOCUMENT  ->  Write/update the doc FIRST
    2. IMPLEMENT ->  Write code to match the doc
    3. TEST      ->  Write tests that verify the doc's spec
    4. VERIFY    ->  If implementation forced doc changes, update the doc
    5. MERGE     ->  Code + docs + tests ship together on one branch

My [CLAUDE.md](http://CLAUDE.md) now has a lookup table: "Working on servers? Read `documentation/04-servers.md` first." Claude reads this before touching any code. Between the starter kit's rules/hooks/agents and the handbook, Claude knows both HOW to write code (conventions) and WHAT to build (specs).

**Audit First, Document Second**

I didn't write 52 docs from memory. I had Claude audit the entire app first:

1. Navigate every page, click every button, submit every form
2. Hit every API endpoint with and without auth
3. Mark findings: PASS / WARN / FAIL / TODO / NEEDS GATING
4. Generate a prioritized fix plan
5. Fix + write documentation simultaneously

\~15% of what I thought was working was broken or half-implemented. The audit caught all of it before I wrote a single fix.

**Git + Testing Discipline**

Every feature gets its own branch (this was already in my starter kit CLAUDE.md). But now the merge gate is stricter:

* Documentation updated
* Code matches the documented spec
* Vitest unit tests pass
* Playwright E2E tests pass
* TypeScript compiles
* No secrets committed (hook-enforced)

The E2E tests don't just check "page loads" -- they verify every interactive element does what the documentation says it does. The docs make writing tests trivial because you're literally testing the spec.

**How It Layers on the Starter Kit**

|Layer|What It Handles|Source|
|:-|:-|:-|
|[CLAUDE.md](http://CLAUDE.md) rules|Conventions, quality gates, no secrets|Starter kit|
|Hooks|Deterministic enforcement (lint, branch, secrets)|Starter kit|
|Agents|Delegated review + test writing|Starter kit|
|Slash commands|Scaffolding, E2E creation, monitoring|Starter kit|
|**Documentation handbook**|**Feature specs, business rules, data models**|**This workflow**|
|**Audit-first methodology**|**Complete app state before fixing**|**This workflow**|
|**Doc -> Code -> Test -> Merge**|**Development lifecycle**|**This workflow**|

The starter kit makes Claude disciplined. The handbook makes Claude informed. Both together is where it clicks.

**Quick Tips**

1. **Audit first, don't write docs from memory.** Have Claude crawl your app and document what actually exists.
2. **One doc per feature, not one giant file.** Claude reads the one it needs.
3. **Business rules matter more than API shapes.** Claude can infer API patterns -- it can't infer that users are limited to 3 in the free tier.
4. **Docs and code ship together.** Same branch, same commit. They drift the moment you separate them.

---

### Rank 4
**r/ClaudeCode** · score=275 · comments=75 · upvote_ratio=0.96 · age=124d · [permalink](https://reddit.com/r/ClaudeCode/comments/1qknr1v/what_i_learned_building_a_full_game_with_claude/)

**What I learned building a full game with Claude Code over 6 months (tips for long-term projects)**


Hey everyone,

Yesterday I released my first game. A retro football manager, playable on Android, PC, and in the browser. 6 months ago I had never written a line of GDScript and didn't know what Godot was. I want to share what I learned along the way – maybe it helps someone who's thinking about a bigger project.

I'm not a developer. I work a full-time job that has nothing to do with tech. I have a toddler at home, which means my coding window was 10pm to midnight, after everyone was asleep. I used the 5x plan and still hit the daily limit more often than I'd like to admit.

What I wanted to build: a football manager like the ones I played as a teenager in the 90s. Simple graphics, deep gameplay, no pay-to-win nonsense. The kind of game I'd actually want to play on my commute.

The search for the right tool

Before I could build anything, I needed to figure out which AI tool could actually handle a project this size. That part alone took about 1-2 months.

I started with Gemini. The generated code had constant bugs, and it struggled to keep context across files. So I switched to ChatGPT, but the context window was too small – after 3-4 files it would forget what I was building and suggest things that contradicted earlier decisions. Cursor was better, but something still felt off for longer projects.

Then I found Claude Code, and things finally clicked. What made the difference: it actually remembers my project. I could say "the TransferManager needs to talk to the SaveGameService" and it knew what I meant without me explaining the entire architecture again. That alone saved hours every week.

One thing I didn't expect: I could write all my prompts in German – my native language. Claude handled it fine. Code stayed in English (variable names, comments, everything), but explanations came in German. I had to remind it every 2-3 prompts ("please respond in German"), but once I accepted that as part of the workflow, it felt much more natural than forcing myself to think in English at 11pm.

The process that worked

With the right tool in place, I needed a way to actually structure the work. The most important decision I made was to not start coding immediately.

Instead, I sat down and mapped out the entire project first. Not just "I want to build a game" but breaking it into 8 playable mini-projects. First: a basic loop where you pick a team and simulate a match. Then: match events like goals and injuries. Then: cup competitions. And so on. Every time I finished one of these kernels, I had something that actually worked. Those small wins kept me going through the months when progress felt slow.

To keep Claude on track across all these features, I wrote down my project rules in a file called claude.md – architecture decisions, naming conventions, how managers communicate with each other. The key was keeping it precise: few words, but the right ones. Here's the thing though: Claude doesn't automatically remember this file. I had to reference it every 2-3 prompts. "Remember claude.md" or "follow the architecture from claude.md." Otherwise it would drift and do its own thing. Annoying at first, but once I accepted this as part of the workflow, it actually worked well.

This discipline extended to how I approached every new feature. I never let Claude just start coding. Instead, every feature started with: "Here's what I want to do. Here's my approach. Do you agree? Any problems you see?" Only after we agreed on the plan did I say "okay, implement it." This caught so many issues before they became bugs buried in 50 files.

Of course, not everything went smoothly. Some bugs took 2 minutes to fix. Others took 100+ prompts. The EU cup bracket system nearly broke me – home and away legs, aggregate scoring, away goals rule. Teams that should have been eliminated kept advancing. I spent three evenings on this, prompt after prompt. At some point I wasn't even sure if the "fix" was actually correct or just moving the bug somewhere else.

That experience taught me something important: you cannot blindly trust AI-generated code. So I started reading every single line Claude produced. Not because I'm paranoid – okay, maybe a little – but because that's how I learned. When something didn't work, debugging together taught me more than any tutorial could have.

And then there were the days when nothing worked at all. Same prompt, different results. Sometimes Claude would nail it on the first try. Other days, garbage output no matter how I rephrased things. I started thinking of it like a casino – some days you're lucky, some days you're not. Eventually I learned to recognize when Claude was "having a bad day" and just try again tomorrow instead of burning through my daily limit on a lost cause.

One bright spot through all of this: GDScript and Godot worked incredibly well. Better than I expected. The model seems well-trained on it, which made the actual game development smoother than the debugging sessions might suggest. And I kept the setup simple – no plugins, no MCP servers, nothing fancy. Just Claude Code out of the box. I tried some plugins early on but dropped them. The base tool is trained well enough.

Beyond the code

Here's what surprised me most about this whole journey: I didn't just use Claude Code for the game itself. Once I got comfortable with it, I started using it for everything around the project too.

I built two websites – one for the game, one for my publisher brand. Both are trilingual (German, English, Turkish). Landing pages, legal pages, the whole thing. Claude Code wrote the HTML, CSS, handled the translations, even helped with the SEO structure.

And all the marketing content came from Claude Code too. Reddit posts, store descriptions, changelogs for 30+ versions, Discord announcements. I'd describe what I needed, it would draft something, I'd edit and refine, and repeat. The amount of text a game release needs is insane – having an AI assistant made it actually manageable.

So in the end, this wasn't just "I built a game with AI." It was: I built a game, two websites, and all the marketing material. Three platforms (Android, PC, Web). Three languages. With zero programming background. That still feels surreal to write.

What I'd do again

Looking back, a few things made the real difference. Planning first – seriously mapping it out before touching code. Keeping the rules file short but precise, and referencing it constantly. Never skipping plan mode. Reading every line. Accepting the casino days instead of fighting them.

If I could tell myself something at the start, it would be: expect to spend time finding the right tool. Those 1-2 months I "lost" on tools that didn't work weren't wasted – they taught me what to look for. And if you're working in a non-English language: try prompting in your native language. It might work better than you expect.

One more thing: my toddler kept me sane. Forces you to stop at midnight. Forces you to step away when you're stuck in a debugging spiral. Boundaries turned out to be a feature, not a bug.

What came out of it

6 months total, including the tool search. Maybe 360 hours of actual work. 120 GDScript files. 22 autoload managers. Match simulation with live events. Transfers, contracts, finances. European cups with group stages and knockout rounds. Stadium editor. Career mode from club manager to national coach. Three languages. Two websites. All the marketing material.


Is it perfect? No. There are rough edges. But it exists. It works. People can play it. That's more than I had 6 months ago.

Curious about other people's experience with longer projects. How do you handle the context drift? The "bad days"? Would love to hear what worked for you.

Happy to answer in German too – ich antworte gerne auf Deutsch!

---

### Rank 5
**r/ClaudeCode** · score=344 · comments=42 · upvote_ratio=0.96 · age=57d · [permalink](https://reddit.com/r/ClaudeCode/comments/1s8oqfn/btw_boris_cherny_shared_15_new_tips_to_use_claude/)

**/btw Boris Cherny shared 15 new tips to use Claude code**

Boris Cherny (created Claude Code) just posted a thread on the features he uses day to day. Half of these I had no idea existed. Here's all 15 with the commands.

**1. Mobile app.** Full Claude Code experience in the iOS/Android Claude app (Code tab, left sidebar). Boris writes a lot of his code from his phone.

**2. Session teleportation.** `claude --teleport` or `/teleport` pulls a cloud session to your local terminal. `/remote-control` goes the other way, control a local session from your phone or browser. He keeps "Enable Remote Control for all sessions" on permanently in `/config`.

**3.** `/loop` and `/schedule`. Tell Claude to run a task on repeat, at a set interval, for up to a week. His actual setup:

* `/loop 5m /babysit` handles code review, rebases, shepherds PRs to production
* `/loop 30m /slack-feedback` creates PRs from Slack feedback automatically
* `/loop /post-merge-sweeper` catches code review comments missed after merge
* `/loop 1h /pr-pruner` closes stale PRs

His advice: turn workflows into skills, then loop them.

**4. Hooks.** Deterministic logic that fires during the agent lifecycle:

* `SessionStart` dynamically loads context each time
* `PreToolUse` logs every bash command
* `PermissionRequest` routes permission prompts to WhatsApp
* `Stop` pokes Claude to keep going when it stops early

If Claude stopping mid-task has been driving you crazy, the Stop hook alone is worth it.

**5. Cowork Dispatch.** Secure remote control for the Claude Desktop app. Uses your MCPs, browser, and computer (with permission). Boris uses it daily for Slack, emails, and file management when he's away from his laptop.

**6. Chrome extension.** His #1 tip: give Claude a way to see what it's building. Without this, Claude is coding blind on frontend work. The extension lets it look at the browser and iterate until the UI looks right. He says it outperforms equivalent MCPs.

7. Desktop app web server testing. Desktop auto-starts your dev server and tests it in a built-in browser. CLI/VSCode can get close with the Chrome extension, but Desktop bundles it natively.

**8. Session forking.** Two ways:

`/branch` from inside a session (creates a branch, resume original with `claude -r <session-id>`)

`claude --resume <session-id> --fork-session` from CLI

**9.** (I always use that one) `/btw` for side queries. Quick question without derailing the agent mid-task. `/btw how do I spell dachshund?` and it answers, then picks up where it left off.

10. Git worktrees (`-w`). Run dozens of parallel Claude sessions in the same repo. `claude -w` spins up a new worktree automatically.

**11.** `/batch`. Fan work out to hundreds or thousands of worktree agents. Migrations, bulk refactors, mass test generation. Anything parallelizable, one command.

**12.** `--bare` flag. Skips auto-loading [CLAUDE.md](http://CLAUDE.md), settings, and MCPs on startup. Up to 10x faster init. Good for scripting and pipelines where you don't need the full context.

**13.** [**CLAUDE.md**](http://CLAUDE.md) **tips.** Keep it under 1,000 tokens. Only include what Claude needs on literally every turn. Use [CLAUDE.md](http://CLAUDE.md) files in subdirectories for context that only loads when relevant.

**14. Custom agents** (`--agent`). Define agents in `.claude/agents/` with restricted tools, custom descriptions, and specific models. Run with `claude --agent=<name>`. Good for read-only agents, specialized reviewers, domain-specific workflows.

**15.** `/voice`. Boris says he does most of his coding by talking to Claude. `/voice` in CLI (hold space to speak), voice button on Desktop, or just iOS dictation.

YOURS TRULY 🙇

(Full thread available here: [https://x.com/qhoang09/status/2039254203722351018](https://x.com/qhoang09/status/2039254203722351018) )

Edit : improved readability

---

## r/Anthropic (top 5 by Reddit relevance)

### Rank 1
**r/Anthropic** · score=168 · comments=41 · upvote_ratio=0.97 · age=277d [gh: 3] · [permalink](https://reddit.com/r/Anthropic/comments/1mxyc2r/how_to_get_the_most_out_of_claude_code_on_pro/)

**How to get the most out of Claude Code on Pro Plan (Guide)**

Keep seeing the same posts about getting limited with CC on Pro Plan and thought I'd share some ideas. I am no expert by any means, just going to share a few tips I've picked up that let me use CC for 3-4 hours with multiple terminals open simultaneously. 

# Awareness of cost

* Checkout [ccusage ](https://github.com/ryoppippi/ccusage)and [install it on your CLI](https://www.reddit.com/r/ClaudeAI/comments/1mlweli/ccusage_now_integrates_with_claude_codes_new/) to see how many tokens/cost you've accumulated
* Become familiar with how large your CLAUDE.md file is, I let CC edit mine and it can get big 
* Keep track of how expensive your chats become, over \~$3 you should really start a new conversation 

# Context reduction

* Initialising Claude Code consumes tokens as it reads your CLAUDE.md, so reduce the file size
* Keep your files small, a 1000 line code file will be more expensive to read and modify
* Create documentation for specific features and instruct CC to review it before tackling a related issue, this will avoid time spent searching for files and understanding the codebase
* Once the conversation reaches $3+ mark, plan to end the task/conversation, every extra prompt will cost a lot more

# Tooling

* Specify folder and document locations using the @<file> command, this avoids letting CC search for files
* Use MCP tools like [Serena](https://github.com/oraios/serena), [Context7](https://github.com/upstash/context7) and other project specific MCP tools that can make your workflow more efficient 

# Workflow

* Start your 5-hour window ASAP! Wake up, start CC, THEN brush your teeth, breakfast, dinner, whatever
* Start new conversations often, token cost doesn't increase linearly from my experience
* Split your workflow into parts, start a new chat for each part. For example:
   * Idea definition - discuss your idea and feasibility
   * Spec creation - create detailed specification 
   * Implementation - actually build the thing/feature
   * Testing - test Claude hasn't been lying 
* Use plan mode, planning saves lives... and tokens
* Avoid auto-accepting when tackling big tasks, CC can run in circles and burn a lot of tokens, unless the task is small and well defined, manual approval only
* Easily review changes on big chats with VSC source control tab (because you are using git right? RIGHT?)

  
Ok, that's all I can think of. Happy to hear corrections and additions.

  


---

### Rank 2
**r/Anthropic** · score=1 · comments=12 · upvote_ratio=0.56 · age=25d · [permalink](https://reddit.com/r/Anthropic/comments/1t29cmf/to_all_my_claude_code_win11_bois_do_you_all_use/)

**To all my Claude Code + Win11 bois: Do you all use WSL2 or a native Windows install? I'm a long time PowerShell developer so I use Pwsh, but lately I've been thinking about switching to WSL2 + Bash. Please confirm or deny my suspicions and evaluate my reasoning!**

I currently use the Official Claude Code plugin in VS Code and have Claude Code installed natively on Windows 11 + Powershell. 

I went with the below Pwsh command as shown [here](https://code.claude.com/docs/en/quickstart):

```
irm https://claude.ai/install.ps1 | iex
```

I am leaning towards switching to WSL2 + Ubuntu 24 + Bash though for several reasons and want as much feedback as possible from all of you glorious vibe-coding bastards.

My chain of thought about the situation right now is below.

---

## The positives

- Claude Code is better and more efficient with Bash than Powershell. However, CC uses Git Bash instead of Powershell by default on Windows 11 which is great but not as good as a full Linux distro.

- Extending on the above, Git Bash is not as extendable as a full distro on WSL2 where I can install any number of CLI tools to extend my workflow like ripgrep, fzf, k9s etc.

- If I go with the WSL2 path, I can also sandbox any tool use or code execution (HUGE reason for me, trying to avoid supply chain attacks or malicious prompt injection poison etc)

- Better integration with Docker (I don't really use docker much and don't see the value here so this is kind of a non-issue for me - if I'm wrong and should be using docker for things feel free to change my mind)

- I can offload ALL of my AI use to the WSL2 instance for resource management. On Win11 this means if I have a runaway plugin spawning tons of processes (claude-mem just did this for me recently) or some MCP server going nuts, I can just terminate wsl2 (`wsl --shutdown`) instead of having to open a task manager app like System Informer and terminate every rogue or zombie process.

---

## The negatives

- I know Powershell like the back of my hand and it makes it really easy to extend claude with custom hooks with powershell. Yes, Powershell is available on Linux as well, but the syntax has to change very specifically for cross-platform use here. (Although I can easily just vibe code bash scripts that do the same thing)

- WSL2 has to be turned on and consumes a lot of resources compared to Claude Code natively using Git Bash.

... I can't really think of any more.

---

Can some of you expert coding masters chime in here?

- Should I go WSL2 + Ubuntu 24.04 + Bash, or stay on Powershell + Git Bash? 
- Should I use a different distro than Ubuntu 24.04 if I go this route? (If you are recommending a distro, please explain why it's better.)
- How good is the Claude Code VS Code plugin when Claude Code is running on WSL2? This is extremely important to me. I currently use it as my main agent (I don't like the CLI) and I have absolutely no idea how the plugin will function when Claude Code is installed in WSL2 instead of on my Win11 OS.

Any other pro-tips from Windows11+WSL2 users here as well would be super awesome.

TIA for any guidance!

---

### Rank 3
**r/Anthropic** · score=2 · comments=2 · upvote_ratio=1.00 · age=24d [media: self+attached] · [permalink](https://reddit.com/r/Anthropic/comments/1t37lgj/claude_code_visual_hooks_subagents_mcp_claudemd/)

**Claude Code Visual: hooks, subagents, MCP, CLAUDE.md**

Been using Claude Code for a couple of months. Still keep forgetting the MCP hook syntax, so I finally just wrote everything down in one place.

The hooks section took me embarrassingly long to get right. PreToolUse vs PostToolUse isn't obvious from the docs, and I kept setting them up backwards. Cost me like half a day.

CLAUDE MD is doing more work than I expected, honestly. Stopped having to re-explain my folder structure and stack every single session. Should've set it up week one, but whatever.

Subagents are still the thing I feel like I'm underusing. The Research → Plan → Execute → Review pattern works, but I haven't fully figured out when to delegate vs just let the main agent handle it.

Also /loop lets you schedule recurring tasks up to 3 days out. Found it by accident. Probably obvious to some people, but it wasn't to me.

If anything's wrong or outdated, let me know. I'll keep updating it.

https://preview.redd.it/nppxvs7hu1zg1.jpg?width=1200&format=pjpg&auto=webp&s=8b1e339598910e6d2577a5beb6a1e35196d74f07



---

### Rank 4
**r/Anthropic** · score=4 · comments=1 · upvote_ratio=0.83 · age=37d [media: self+attached] · [permalink](https://reddit.com/r/Anthropic/comments/1sqo7y4/claude_code_visual_hooks_subagents_mcp_claudemd/)

**Claude Code Visual: hooks, subagents, MCP, CLAUDE.md**

Been using Claude Code for a couple of months. Still keep forgetting the MCP hook syntax, so I finally just wrote everything down in one place.

The hooks section took me embarrassingly long to get right. PreToolUse vs PostToolUse isn't obvious from the docs, and I kept setting them up backwards. Cost me like half a day.

CLAUDE MD is doing more work than I expected, honestly. Stopped having to re-explain my folder structure and stack every single session. Should've set it up week one, but whatever.

Subagents are still the thing I feel like I'm underusing. The Research → Plan → Execute → Review pattern works, but I haven't fully figured out when to delegate vs just let the main agent handle it.

Also /loop lets you schedule recurring tasks up to 3 days out. Found it by accident. Probably obvious to some people, but it wasn't to me.

If anything's wrong or outdated, let me know. I'll keep updating it.

https://preview.redd.it/c1avi59ubcwg1.jpg?width=1080&format=pjpg&auto=webp&s=c6ff48a9846a8d9c3cf954d3fc3e41abd82c3c0f



---

### Rank 5
**r/Anthropic** · score=1 · comments=2 · upvote_ratio=0.67 · age=51d [media: self+attached] · [permalink](https://reddit.com/r/Anthropic/comments/1sen3gw/anyone_else_find_claude_code_inconsistent_this/)

**Anyone else find claude code inconsistent? this helped me**

I’ve been messing around with Claude Code for a couple of weeks now (mostly on a backend project), and I kept forgetting what actually worked vs what just sounded good in the docs. So I saved this cheat sheet someone made and started using it as a reference.

A few things that actually made a difference for me:

* **Claude MD> prompts** I was over-focusing on prompts early on. Didn’t help much. Once I wrote a proper **Claude MD** with clear structure and rules, outputs stopped being random.
* **/plan before code.** If you skip this, it just jumps into code, and you get something that “works” but feels off. Planning step slows it down in a good way.
* **/agents is useful… sometimes.** When it works, it’s great for splitting tasks (tests, small features, etc). But yeah, I’ve had it behave weird a few times too.
* **/compact helps more than you think.** Long chats = worse output. Didn’t notice it at first, but after a while, things get sloppy. Compact fixes that.
* **/MCP feels powerful, but the setup is a bit annoying.** Still figuring this out. But direct access to logs/data is clearly better than pasting stuff.
* **/ralph-loop → be careful** Tried it without clear stopping rules… it just kept going. Useful, but easy to overuse.

I was basically just winging it before.

Once I started adding a bit of structure (rules, planning), it got way less random, still not perfect though.

Curious if others are seeing the same or if it’s just me messing it up.

Also, if anyone has MCP set up properly, would love to know how you’re using it?

https://preview.redd.it/5lf7bihgfptg1.jpg?width=1206&format=pjpg&auto=webp&s=fc66758d33a153130995fe4f96ad70fd971e257a



---

## r/claude (top 5 by Reddit relevance)

### Rank 1
**r/claude** · score=4 · comments=19 · upvote_ratio=0.75 · age=45d · [permalink](https://reddit.com/r/claude/comments/1sj7hq5/best_local_models_for_an_8gb_macbook_building_a/)

**Best local models for an 8GB MacBook? Building a 4-agent workflow with Claude Code.**

Hey everyone,

I’m currently using Claude Code to build and orchestrate an automated, 4-agent workflow to handle value-first SEO content and inbound lead categorization for a healthcare listing platform.

The catch: I am developing all of this on a MacBook with **8GB of unified memory**.

I know 8GB is a serious bottleneck for local AI, so I will likely need to run these agents sequentially, swapping models in and out of memory as Claude Code coordinates the tasks. I’ve divided the workflow into four distinct roles:

* **The Generator (Research & Drafting Agent):** Needs to follow system prompts well to draft long-form, educational content.
* **The Executor (Submission & Action Agent):** Doesn't need to be overly creative, but needs rock-solid JSON output and tool-calling capabilities to execute actions.
* **The Evaluator (Lead Categorization & Q&A Agent):** Needs strong logical reasoning to accurately classify inbound leads based on specific criteria.
* **The Memory & Synthesis Layer (Strategy Agent):** Needs a decent context window to analyze the history and synthesize the overarching strategy.

Given the RAM limit and the fact that I'm setting this up via Claude Code, am I best off using a heavily quantized 8B model (like Llama 3 or Llama 3.1 8B Q4) across the board? Or should I be looking at smaller 2B–4B models (like Qwen 2.5, Phi-3 Mini, or Gemma 2 2B) for specific tasks to save overhead?

Also, if anyone has tips for optimizing local model swapping while working with Claude Code, I'd hugely appreciate it!

Thanks in advance.

---

### Rank 2
**r/claude** · score=4 · comments=16 · upvote_ratio=1.00 · age=54d · [permalink](https://reddit.com/r/claude/comments/1sbxzif/how_are_you_handling_token_waste_in_ai_cli_tools/)

**How are you handling "Token Waste" in AI CLI tools (like Claude Code)? Here’s my strategy.**

I’ve been using AI CLI agents heavily lately, and while they are game-changers, the token consumption is getting out of hand. I noticed that 80-90% of what is sent to the context window is often just "noise."

Every time the agent reads a 1,000-line file just to see one 20-line function, or re-reads a config file that hasn't changed in 3 hours, we are literally burning money and filling up the context window for nothing.

**I’ve been experimenting with a "Zero-Waste" workflow. Here is what worked for me:**

* **Semantic Chunks over Full Reads:** Instead of letting the agent read the whole file, I force it to use tools that extract specific functions/classes using AST or regex.
* **The "Stat-Hash" Shortcut:** Before any read, I check the file’s `mtime` and `size`. If it matches my local cache, I tell the agent "This file hasn't changed," saving 100% of those tokens.
* **Log Deduplication:** Reading raw logs is a token killer. Grouping 500 identical "Connection Refused" errors into a single line with a `(x500)` tag saves about 98% in log-heavy sessions.
* **Context Checkpoints:** When I hit \~80% context capacity, I have the agent generate a "Resume Snapshot" (a 300-token summary of progress and decisions) then I start a fresh session. It's much cheaper than let it "forget" things mid-task.

**I'm curious to hear from the experts here:**

1. How are you managing long sessions without hitting the "Context Collapse" (where the AI starts getting stupid/forgetful)?
2. Do you have any specific tricks to prevent the agent from re-reading the same files over and over?
3. Is anyone using local SQLite caching for file summaries?

Let’s share some optimization tips—tokens aren't cheap and context space is precious!

---

### Rank 3
**r/claude** · score=2 · comments=2 · upvote_ratio=1.00 · age=13d · [permalink](https://reddit.com/r/claude/comments/1td388p/solodev_side_project_mobileweb_minigame_claude/)

**Solo-dev side project (mobile-web mini-game) — Claude wrote most of the code, now I'm stuck on assets**

👋 Quick heads-up before we start: I'm a Korean solo dev and my English isn't great, so I used Claude to help me write this post. Please bear with me if anything reads a bit off — happy to clarify in the comments.

# What I'm building

A mobile-web baseball pitching mini-game. Stop a moving white bar inside the green zone to throw a strike. 3 strikes = stage clear, 4 balls = game over. Random "conditions" (hangover, stomach ache, flu, gambling debt, personal life crisis) modify each pitch's difficulty.

It's a tiny side project I've been hacking on between work. Claude Code wrote something like 90%+ of the codebase — React 19 + Vite 7 + Tailwind v4 + Framer Motion + Zustand. I drive, Claude types.

# What I just shipped (the revamp)

1. **Design system rewrite** — tokens, motion presets, a unified `ScreenRoot` / `ScreenStage` layout shared across all 8 screens. Consolidated my old comic + announcement screens into one variant-driven `ResultCinematic`.
2. **New 5-condition system** replacing the old pressure/weather pair — hangover 🍺, stomach 🤢, flu 🤒, gambling 🃏, personal 🖼️. Each has 2–3 gameplay effects (jitter, visual noise, speed-up, zone shrink, delayed feedback).
3. **Korean + English i18n** with a Zustand-persisted toggle in the top-right.
4. **PC gauge stutter fixed** — caching track width via `ResizeObserver`, dropping the button drop-shadow animation during gameplay, capping content to 480px on desktop.
5. **Ad banner + Ko-fi tip jar + analytics** (GA4 + Clarity) so the project can stay free without breaking gameplay clicks.

A few Claude-specific bits worth mentioning:

* I set up a small **agent/skill harness** under `.claude/agents/` and `.claude/skills/` — a `design-auditor` (Explore) → `design-fixer` → `design-qa` pipeline. This actually caught most of the layout inconsistencies during the revamp. Way better than one big "review everything" prompt.
* Used plan mode heavily so I could course-correct before any code got written.
* The Opus 4.7 (1M context) window made it feasible to throw the whole `src/screens/` tree plus design tokens at it in one shot.

# Where I'm stuck — asset creation with Claude

The game still uses inline SVG and system fonts, and `public/sounds/` is empty (Howler.js is installed, just nothing to play). I'd love community advice on:

1. **Image/sprite assets** — has anyone used Claude (canvas-design skill, artifacts, or just direct prompting) to produce game-ready PNG/SVG that doesn't scream "AI default"? Any workflow tips?
2. **Sound effects** — short SFX like a strike chime, ball whoosh, UI clicks. Is there a Claude-friendly pipeline (prompt → some audio tool → wav)? Or do people just outsource this to dedicated tools (Suno, ElevenLabs, freesound)?
3. **Custom fonts** — open to free Google Fonts, but curious if anyone designs custom display fonts with Claude in the loop.

Even pointers to good threads/posts would help a ton.

# Tech stack (for the curious)

React 19 (strict) · Vite 7 · Tailwind v4 · Framer Motion (LazyMotion) · Zustand · Howler.js (idle) · react-ga4 + Clarity · Cloudflare Pages

🎮 Play: [https://baseball-game-8wx.pages.dev/](https://baseball-game-8wx.pages.dev/)

Thanks for reading — and apologies again if my English wanders. 🙇

---

### Rank 4
**r/claude** · score=0 · comments=2 · upvote_ratio=0.33 · age=13d · [permalink](https://reddit.com/r/claude/comments/1td391n/solodev_side_project_mobileweb_minigame_claude/)

**Solo-dev side project (mobile-web mini-game) — Claude wrote most of the code, now I'm stuck on assets**

👋 Quick heads-up before we start: I'm a Korean solo dev and my English isn't great, so I used Claude to help me write this post. Please bear with me if anything reads a bit off — happy to clarify in the comments.

# What I'm building

A mobile-web baseball pitching mini-game. Stop a moving white bar inside the green zone to throw a strike. 3 strikes = stage clear, 4 balls = game over. Random "conditions" (hangover, stomach ache, flu, gambling debt, personal life crisis) modify each pitch's difficulty.

It's a tiny side project I've been hacking on between work. Claude Code wrote something like 90%+ of the codebase — React 19 + Vite 7 + Tailwind v4 + Framer Motion + Zustand. I drive, Claude types.

# What I just shipped (the revamp)

1. **Design system rewrite** — tokens, motion presets, a unified `ScreenRoot` / `ScreenStage` layout shared across all 8 screens. Consolidated my old comic + announcement screens into one variant-driven `ResultCinematic`.
2. **New 5-condition system** replacing the old pressure/weather pair — hangover 🍺, stomach 🤢, flu 🤒, gambling 🃏, personal 🖼️. Each has 2–3 gameplay effects (jitter, visual noise, speed-up, zone shrink, delayed feedback).
3. **Korean + English i18n** with a Zustand-persisted toggle in the top-right.
4. **PC gauge stutter fixed** — caching track width via `ResizeObserver`, dropping the button drop-shadow animation during gameplay, capping content to 480px on desktop.
5. **Ad banner + Ko-fi tip jar + analytics** (GA4 + Clarity) so the project can stay free without breaking gameplay clicks.

A few Claude-specific bits worth mentioning:

* I set up a small **agent/skill harness** under `.claude/agents/` and `.claude/skills/` — a `design-auditor` (Explore) → `design-fixer` → `design-qa` pipeline. This actually caught most of the layout inconsistencies during the revamp. Way better than one big "review everything" prompt.
* Used plan mode heavily so I could course-correct before any code got written.
* The Opus 4.7 (1M context) window made it feasible to throw the whole `src/screens/` tree plus design tokens at it in one shot.

# Where I'm stuck — asset creation with Claude

The game still uses inline SVG and system fonts, and `public/sounds/` is empty (Howler.js is installed, just nothing to play). I'd love community advice on:

1. **Image/sprite assets** — has anyone used Claude (canvas-design skill, artifacts, or just direct prompting) to produce game-ready PNG/SVG that doesn't scream "AI default"? Any workflow tips?
2. **Sound effects** — short SFX like a strike chime, ball whoosh, UI clicks. Is there a Claude-friendly pipeline (prompt → some audio tool → wav)? Or do people just outsource this to dedicated tools (Suno, ElevenLabs, freesound)?
3. **Custom fonts** — open to free Google Fonts, but curious if anyone designs custom display fonts with Claude in the loop.

Even pointers to good threads/posts would help a ton.

# Tech stack (for the curious)

React 19 (strict) · Vite 7 · Tailwind v4 · Framer Motion (LazyMotion) · Zustand · Howler.js (idle) · react-ga4 + Clarity · Cloudflare Pages

🎮 Play: [https://baseball-game-8wx.pages.dev/](https://baseball-game-8wx.pages.dev/)

Thanks for reading — and apologies again if my English wanders. 🙇

---

### Rank 5
**r/claude** · score=6 · comments=2 · upvote_ratio=1.00 · age=43d · [permalink](https://reddit.com/r/claude/comments/1slfug5/useful_workflow_for_claude_code_or_cowork_for_job/)

**Useful workflow for Claude Code or Cowork for job hunting**

I have been using Claude Cowork to assist in looking for new work.

I created a job-search folder with a resumes sub-folder and a cover-letters sub-folder. I provided examples of my previous resumes and cover-letters in each folder.

Here is the [CLAUDE.md](http://CLAUDE.md) file in the root of the job-search folder. Edit the **About You** section below with your own details or have Claude interview you to get this filled out. 

To use this, navigate to the job-search folder with Claude Code or Cowork, and copy in a job description. Claude will use the information you've provided to create a targeted job description and resume for you to use as a starting point to apply for the job.

\---------

<This is the text of the [CLAUDE.md](http://CLAUDE.md) file>

# Job Search Assistant

# Purpose

This is your job search workspace. When you drop a job description into the chat, I'll automatically:

1. **Create a targeted resume** saved to the `resumes/` folder
2. **Create a targeted cover letter** saved to the `cover-letters/` folder

Both are `.docx` files, formatted and ready to send.

# About You

**Name:** \[Your full name\]  
**Email:** \[[your@email.com](mailto:your@email.com)\]  
**Phone:** \[your phone number\]  
**Location:** \[City, State\]

# Career Summary

\[2-3 sentences describing who you are professionally, what you do, and what kind of roles you're targeting.\]

# Education

* \[Degree\], \[University\], \[Graduation date\] — \[Optional emphasis/focus\]

# Most Recent Role

* ***\[Title\]***, \[Company Name\], \[City, State\] (\[Start\] – \[End\])
* \[2-3 sentences describing the role, team size, scope\]
* Key achievements:
   * \[Achievement with metric if available\]
   * \[Achievement with metric if available\]
   * \[Achievement with metric if available\]

# Previous Experience

* ***\[Title\]***, \[Company\] (\[Start\] – \[End\]) — \[1-2 sentence description, team size, budget if relevant\]
* ***\[Title\]***, \[Company\] (\[Start\] – \[End\]) — \[1-2 sentence description\]
* \[Continue as needed...\]

# Core Competencies

* **Leadership:** \[e.g. Cross-functional teams of 50+, multi-site management, change leadership\]
* **Cloud & Infrastructure:** \[e.g. Azure, AWS, hybrid cloud, network architecture\]
* **Security & Compliance:** \[e.g. SOC 2, HIPAA, PCI, NIST, SOX\]
* **Tools & Platforms:** \[e.g. Salesforce, M365, ServiceNow, JIRA\]
* **Databases:** \[e.g. SQL Server, Oracle, PostgreSQL\]
* **Automation:** \[e.g. Ansible, Terraform, PowerShell, Python\]
* **Frameworks:** \[e.g. ITIL, Agile, DevOps, SDLC\]
* **Budget Management:** \[e.g. $XM budgets, vendor negotiation, cost optimization\]

# Key Achievements (Quantifiable)

These are your reusable proof points. Use them when they fit — don't force them.

* \[e.g. "Managed team of 45 across 3 states"\]
* \[e.g. "Reduced infrastructure costs by $2M annually through cloud migration"\]
* \[e.g. "Secured $1.2M in new contracts through compliance certification"\]
* \[e.g. "Improved customer NPS from 42 to 67 through portal modernization"\]
* \[e.g. "Led ERP migration for 2,000+ employee organization"\]

# Workflow: When You Drop a Job Description

# Step 1: Analyze the Role

I'll identify:

* Company name, role title, and level
* Must-have vs. nice-to-have requirements
* Industry context and any stated values/mission
* Specific technologies, certifications, or frameworks mentioned

# Step 2: Create a Targeted Resume

* Reference existing resumes in `resumes/` for structure and formatting
* Use the **docx skill** to generate the file
* Tailor the summary to match the specific role and company
* Reorder and emphasize experience that aligns with the job requirements
* Adjust wording to mirror the role's language — *without* sounding like you copied the job description
* **File naming:** `Your Name - [Company] Resume.docx`
* **Save to:** `resumes/`

# Step 3: Create a Targeted Cover Letter

* Reference existing cover letters in `cover-letters/` for tone and style
* Write in your natural voice: professional but genuine, confident without being boastful
* Cover letter style characteristics:
   * Opens with a direct statement of interest
   * Connects your experience to the company's specific mission/values when possible
   * Uses concrete examples with numbers, woven into natural storytelling
   * Shows self-awareness and collaborative mindset
   * Closes warmly with a clear call to action
   * Signs off with contact info
* **File naming:** `[Company] Cover Letter - Your Name.docx`
* **Save to:** `cover-letters/`

# Step 4: Present Results

I'll give you:

* Links to both files
* A brief summary of how each was tailored
* Any gaps or concerns (e.g., a required skill you don't have)

# Style Guidelines

# Resume

* Professional, achievement-focused
* Lead with action verbs: Led, Orchestrated, Implemented, Spearheaded, Architected, Delivered
* Quantify results wherever you have real numbers
* Keep it to 2 pages max
* Standard sections: Summary, Experience, Education, Technical Skills

# Cover Letter

* Conversational and genuine — not stiff or corporate
* First person, active voice
* 4–6 paragraphs
* Show personality and genuine enthusiasm without being over the top
* Don't just repeat the resume — tell the story behind the achievements
* Always include your phone and email at the bottom

# Guardrails

# Don't Write to the Test

* Your summary and bullets should sound like a real person describing their career — **not** like someone who read the job description and parroted every keyword back
* It's fine to align language with the role, but do it subtly. Your experience should speak for itself
* If the summary reads like a keyword cloud stitched into paragraph form, I'll rewrite it

# No Hallucinating or Inflating

* **Never fabricate experience** that isn't in your background
* **Never invent metrics** like "improved X by Y%" unless they're real
* If a bullet needs a number and you don't have one, write the bullet without it — don't make one up
* Reframing real experience with different emphasis is fine; inventing new experience is not

# Ask When Uncertain

* If the role calls for something and it's unclear whether you have relevant experience, **I'll ask you** rather than assuming
* You'd rather answer a quick question than correct a resume that overstates your background

# Tips for Your Own Version

1. **Be specific about your achievements** — the more real numbers and outcomes you give me, the better the output
2. **Include variety in your work history** — even if a previous role seems irrelevant, the skills may transfer
3. **Tell me your voice** — if you have an existing cover letter you like, drop it in `cover-letters/` as a style reference
4. **Flag dealbreakers** — if a role asks for something you actively don't have, tell me and I'll help you decide whether to apply anyway

---
