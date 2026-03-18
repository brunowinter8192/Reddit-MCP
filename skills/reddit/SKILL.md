---
name: reddit-research
description: Reddit search strategy and tool usage
---

# Reddit MCP Tools — Search Strategy

## Research Workflow

### Discovery-First Pattern

For any research task where subreddits are NOT already known:

```
1. DISCOVER — search_subreddits("topic") → identify relevant communities
2. SEARCH — search_subreddit / search_posts in those communities
3. DEEP DIVE — get_post_comments on top results
```

**Skip Discovery when:** User specifies subreddits ("search in r/python") or the community is obvious.

### Search Modes

- **Targeted search** (user wants specific discussion, answer, or experience):
  The user has context. Use precise, short queries. Use `search_subreddit` if the community is known. Always read comments on top results — titles are clickbait, value is in the discussion.
  1. `search_subreddit` with known subreddit, or `search_posts` for broad search
  2. Check top 3-5 results by score
  3. `get_post_comments` on the most relevant posts
  4. Only after 2-3 failed query reformulations → ask user for better keywords

- **Exploratory search** (user wants landscape, opinions, trends):
  The user has no specific target. Use broader queries, try multiple subreddits, skim many posts before deep-diving.
  Example: "What does Reddit think about X?" → search_posts with several query variations, skim titles/scores, deep-dive top 3.

- **Browsing** (user wants to see what's hot, no specific query):
  No search query needed. Use listing tools directly.

- **User research** (user wants to see a specific user's activity):
  Use `get_user_posts` to fetch all posts by a Reddit user. Use `get_user_comments` to see their comment history (discussion style, expertise areas, comment scores).

**Detection:** "Find discussion about X" → targeted. "What does Reddit think about X?" → exploratory. "What's hot in r/X?" → browsing. "What has u/X posted?" / "What does u/X comment on?" → user research. "Where do people discuss X?" → discovery first.

## Query Strategy

Reddit search is weak. Systematic reformulation is essential.

**Minimum:** 2-3 query variations per research task.

**Techniques:**
- **Synonyms:** auth → authentication → login → sign-in
- **Abstraction levels:** specific ("FastAPI JWT") → broad ("Python API auth")
- **Community language:** technical ("rate limiting") → casual ("API throttling")
- **Problem framing:** "how to X" → "X not working" → "best X library"

**When queries fail:** Don't repeat the same keywords. Change abstraction level or try a different subreddit. After 3 failed reformulations → ask user for better keywords.

## Tool Selection

| Goal | Primary Tool | Secondary |
|------|-------------|-----------|
| Discover communities for a topic | search_subreddits | search_subreddit |
| Find discussions on a topic | search_posts | get_post_comments |
| Find community-specific advice | search_subreddit | get_post_comments |
| Understand community opinion | search_posts | get_post_comments (top 3-5) |
| Browse trending in a subreddit | get_hot_posts | get_post_comments |
| Best posts over a time period | get_top_posts | get_post_comments |
| Early-stage rising content | get_rising_posts | get_post_comments |
| Latest posts in a subreddit | get_new_posts | get_post_comments |
| See a user's post history | get_user_posts | get_post_comments |
| See a user's comment history | get_user_comments | get_post_comments |
| Deep dive into a thread | get_post_comments | — |

### Listing Tool Decision Tree

| Question | Tool |
|----------|------|
| What's currently trending? | `get_hot_posts` |
| What was best in time period X? | `get_top_posts` (with time_filter) |
| What's gaining traction right now? | `get_rising_posts` |
| What's brand new? | `get_new_posts` |
| Which communities exist for topic X? | `search_subreddits` |

## Subagent Dispatch (reddit-search)

| Agent | subagent_type | Model | Output |
|-------|---------------|-------|--------|
| reddit-search | `reddit-search` | Haiku | Structured results: Subreddit + Post ID + Summary |

**Usage:** `Task(subagent_type="reddit-search", prompt="...")`

### When to Dispatch

**DEFAULT: Dispatch first.** For any research task, dispatch the subagent BEFORE searching yourself. The sub does the broad sweep, you verify and deep-dive based on its findings.

- Multi-query research (>2 different search queries needed)
- Deep-diving >3 posts (reading comments is expensive)
- User wants a curated list of actionable threads
- Exploratory search across multiple subreddits

### When NOT to Dispatch (do it yourself)

- Single post lookup with known post_id
- Quick one-off search with 1-2 results needed
- You already have the post URL and just need comments

### Workflow: Dispatch First → Verify

**1. Dispatch (subagent)**
- Include: research question, suggested subreddits (or "discover relevant communities"), time filter, sort preference
- Include query variations to try
- Agent searches + reads comments + filters for actionable content
- Agent returns: structured results with explicit Subreddit + Post ID per result

**2. Verify (you)**
- Pick 1-2 results from agent output
- Call `get_post_comments(subreddit="X", post_id="Y")` using the explicit fields from agent output
- Verify the summary matches actual discussion tone

**3. Present to user**
- Include verified results
- Flag any unverified claims

### How to Prompt

**BAD:**
- "Search Reddit for Python" (too vague)
- "Find discussions about X" (no scope)

**GOOD:**
```
Research: Best practices for FastAPI authentication

Suggested subreddits: FastAPI, Python, webdev
(or: Discover relevant subreddits first)
Time filter: year
Sort: top (for proven content)

Query variations to try:
- "fastapi authentication"
- "python api auth jwt"
- "fastapi login tutorial"

Focus on: Tutorials, real-world experiences, common pitfalls
```

### After Agent Returns

**Agent = Scout, not Authority**

**You MUST:**
1. Read agent output — each result has `Subreddit: X | Post ID: Y`
2. Call `get_post_comments(subreddit="X", post_id="Y")` on at least 1 result
3. Verify summary matches actual comment sentiment
4. Never present agent summaries without at least 1 verification

**Limitation:** Subagent tool-call parameters (e.g., whether `filter_spam=True` was set) are NOT visible to you. You cannot verify parameter usage from output alone. Verification only via: (a) your own MCP calls with the same parameters, (b) user-provided agent logs.

## Search Tips

- **Reddit search is weak** — use short, keyword-focused queries (2-4 words)
- **Try multiple formulations** — same topic, different keywords (see Query Strategy)
- `sort_by=top` + `time_filter=year` → proven, high-quality content
- `sort_by=new` → recent developments, latest experiences
- `sort_by=comments` → most-discussed threads (often most useful)
- **Always read comments** — post titles are clickbait, real value is in discussion
- **Subreddit matters** — r/python vs r/learnpython have very different content quality

## Server-Side Guardrails

The server enforces minimum values (floors) and caps. Agent cannot go below floors — values are silently corrected.

| Tool | Parameter | Floor | Cap |
|------|-----------|-------|-----|
| search_posts | limit | 10 | 100 |
| search_subreddit | limit | 10 | 100 |
| search_subreddits | limit | 5 | 100 |
| get_hot/top/new/rising_posts | limit | 10 | 100 |
| get_user_posts/comments | limit | 10 | 100 |
| get_post_comments | limit | 25 | 500 |
| get_post_comments | depth | 20 | 50 |

**Result Strategy:**
- Search tools: fetch 10-25 results, deep dive (get_post_comments) on top 3-5 by relevance/score
- get_post_comments: default floors (limit=25, depth=20) handle most threads. Increase limit to 100-200 for threads with 100+ comments.

## Ecosystem Thinking bei Community-Recherche

When exploring Reddit discussions about tools, patterns, or architectural concepts:
- Evaluate applicability across the user's ENTIRE plugin ecosystem, not just the current repo
- User has 5+ MCP plugins (Reddit, GitHub, RAG, SearXNG, Arxiv) with growing infrastructure
- A Reddit post about "MCP tool-calling alternatives" potentially affects ALL plugins
- Do NOT dismiss concepts as "not relevant for us" because the current repo isn't directly affected
- Instead ask: "Is this relevant only for this project or across your setup?"
- Concrete failure (2026-03-12): Dismissed MCP code-execution pattern as "we're on the tool side, not the runtime side" — user correctly pointed out that the LLM IS the runtime side. Then proposed a single-repo fix when the problem was cross-server orchestration.

## Known Limitations

- **Rate limited** (~10 req/min, read-only, no authentication)
- **Reddit search is basic** — no advanced query syntax like GitHub
- **sort_by options differ** between search tools (relevance/hot/top/new/comments) and comments tool (best/top/new/controversial/old/qa)
- **Old posts** may have deleted/removed comments
- **filter_spam** on get_post_comments removes AutoModerator, bots, and [deleted] authors
