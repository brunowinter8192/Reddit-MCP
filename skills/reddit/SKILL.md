---
name: reddit-research
description: Reddit search strategy and tool usage
---

# Reddit MCP Tools — Search Strategy

## Search Strategy

Two fundamentally different search modes:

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
  No search query needed. Use listing tools to see posts in a subreddit without a search query.
  - `get_hot_posts` — currently trending posts
  - `get_top_posts` — highest-scoring posts over a time period (use time_filter to control range)
  - `get_rising_posts` — posts gaining traction early (real-time, no time filter)
  Example: "What's trending in r/python?" → get_hot_posts. "Best posts this month?" → get_top_posts with time_filter=month.

- **User research** (user wants to see a specific user's posts):
  Use `get_user_posts` to fetch all posts by a Reddit user.
  Example: "What has u/spez posted?" → get_user_posts with username="spez".

**Detection:** "Find discussion about X" → targeted. "What does Reddit think about X?" → exploratory. "What's hot in r/X?" → browsing. "What has u/X posted?" → user research.

## Tool Selection

| Goal | Primary Tool | Secondary |
|------|-------------|-----------|
| Find discussions on a topic | search_posts | get_post_comments |
| Find community-specific advice | search_subreddit | get_post_comments |
| Understand community opinion | search_posts | get_post_comments (top 3-5) |
| Browse trending in a subreddit | get_hot_posts | get_post_comments |
| Best posts over a time period | get_top_posts | get_post_comments |
| Early-stage rising content | get_rising_posts | get_post_comments |
| See a user's post history | get_user_posts | get_post_comments |
| Deep dive into a thread | get_post_comments | — |

## Subagent Dispatch (reddit-search)

| Agent | subagent_type | Model | Output |
|-------|---------------|-------|--------|
| reddit-search | `reddit-search` | Haiku | URLs + 1-2 sentence summaries |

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
- Include: research question, suggested subreddits, time filter, sort preference
- Agent searches + reads comments + filters for actionable content
- Agent returns: URLs with summaries capturing actual community discussion

**2. Verify (you)**
- Spot-check at least 1 post: call `get_post_comments` yourself
- Verify the summary matches actual discussion tone
- Check URLs are valid (subreddit + post_id format)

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
Time filter: year
Sort: top (for proven content)

Focus on: Tutorials, real-world experiences, common pitfalls
```

### After Agent Returns

**Agent = Scout, not Authority**

**You MUST:**
1. Spot-check at least 1 URL by calling `get_post_comments`
2. Verify summary matches actual comment sentiment
3. Never present agent summaries without at least 1 verification

**Limitation:** Subagent tool-call parameters (e.g., whether `filter_spam=True` was set) are NOT visible to you. You cannot verify parameter usage from output alone. Verification only via: (a) your own MCP calls with the same parameters, (b) user-provided agent logs.

## Search Tips

- **Reddit search is weak** — use short, keyword-focused queries (2-4 words)
- **Try multiple formulations** — same topic, different keywords
- `sort_by=top` + `time_filter=year` → proven, high-quality content
- `sort_by=new` → recent developments, latest experiences
- `sort_by=comments` → most-discussed threads (often most useful)
- **Always read comments** — post titles are clickbait, real value is in discussion
- **Subreddit matters** — r/python vs r/learnpython have very different content quality

## Result Limits

**search_posts / search_subreddit:**
- Fetch: 10-25 results
- Deep dive (get_post_comments): Top 3-5 by relevance/score
- Skim rest: Only for outliers or alternative perspectives

**get_post_comments:**
- limit=50 sufficient for most threads
- Increase to 100-200 for threads with 100+ comments
- depth=3 default handles most discussions
- Increase depth for deeply nested technical debates

## Known Limitations

- **Rate limited** (~10 req/min, read-only, no authentication)
- **Reddit search is basic** — no advanced query syntax like GitHub
- **sort_by options differ** between search tools (relevance/hot/top/new/comments) and comments tool (best/top/new/controversial/old/qa)
- **Old posts** may have deleted/removed comments
- **filter_spam** on get_post_comments removes AutoModerator, bots, and [deleted] authors
