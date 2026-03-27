---
name: agent-reddit-search
description: Reddit MCP tool reference for search agents
---

# Reddit MCP Tools — Reference

## Tools by Category

### Subreddit Discovery

| Tool | Purpose |
|------|---------|
| search_subreddits | Find relevant subreddit communities by topic (subscriber count, description) |

### Post Discovery

| Tool | Purpose |
|------|---------|
| search_posts | Find posts across all of Reddit by keyword |
| search_subreddit | Find posts within a specific community |
| get_hot_posts | Browse currently trending posts in a subreddit (no query needed) |
| get_top_posts | Highest-scoring posts in a subreddit over a time period |
| get_rising_posts | Posts gaining traction early in a subreddit (real-time) |
| get_new_posts | Most recent posts in a subreddit (chronological, no query needed) |
| get_user_posts | All submitted posts by a specific Reddit user |
| get_user_comments | All comments by a specific Reddit user (discussion style, expertise) |

### Discussion Deep Dive

| Tool | Purpose |
|------|---------|
| get_post_comments | Read post details and full comment tree |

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

- **Targeted search** (specific discussion, answer, or experience):
  Use precise, short queries. Use `search_subreddit` if the community is known. Always read comments on top results — titles are clickbait, value is in the discussion.
  1. `search_subreddit` with known subreddit, or `search_posts` for broad search
  2. Check top 3-5 results by score
  3. `get_post_comments` on the most relevant posts
  4. Only after 2-3 failed query reformulations → report as NOT FOUND

- **Exploratory search** (landscape, opinions, trends):
  Use broader queries, try multiple subreddits, skim many posts before deep-diving.

- **Browsing** (what's hot, no specific query):
  No search query needed. Use listing tools directly.

- **User research** (specific user's activity):
  Use `get_user_posts` for post history. Use `get_user_comments` for comment history (discussion style, expertise areas, scores).

**Detection:** "Find discussion about X" → targeted. "What does Reddit think about X?" → exploratory. "What's hot in r/X?" → browsing. "What has u/X posted?" → user research. "Where do people discuss X?" → discovery first.

### Listing Tool Decision Tree

| Question | Tool |
|----------|------|
| What's currently trending? | `get_hot_posts` |
| What was best in time period X? | `get_top_posts` (with time_filter) |
| What's gaining traction right now? | `get_rising_posts` |
| What's brand new? | `get_new_posts` |
| Which communities exist for topic X? | `search_subreddits` |

### Query Strategy

Reddit search is weak. Systematic reformulation is essential.

**Minimum:** 2-3 query variations per research task.

**Techniques:**
- **Synonyms:** auth → authentication → login → sign-in
- **Abstraction levels:** specific ("FastAPI JWT") → broad ("Python API auth")
- **Community language:** technical ("rate limiting") → casual ("API throttling")
- **Problem framing:** "how to X" → "X not working" → "best X library"

**When queries fail:** Don't repeat the same keywords. Change abstraction level or try a different subreddit. After 3 failed reformulations → report as NOT FOUND with queries attempted.

## Parameter Reference

### search_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| query | str | required | Search terms (e.g., "python async programming") |
| sort_by | relevance/hot/top/new/comments | relevance | Sort by: relevance (best match), hot (trending), top (highest score), new (recent), comments (most discussed) |
| time_filter | hour/day/week/month/year/all | all | Time range for results |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### search_subreddit

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix (e.g., "python", "learnprogramming") |
| query | str | required | Search terms within the subreddit |
| sort_by | relevance/hot/top/new/comments | relevance | Sort order |
| time_filter | hour/day/week/month/year/all | all | Time range for results |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_hot_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix (e.g., "python", "machinelearning") |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_top_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix (e.g., "python", "machinelearning") |
| time_filter | hour/day/week/month/year/all | week | Time period for top posts |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_rising_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix (e.g., "python", "machinelearning") |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_new_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix (e.g., "python", "machinelearning") |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### search_subreddits

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| query | str | required | Search query to find subreddits (e.g., "machine learning", "rust programming") |
| sort_by | relevance/activity | relevance | Sort by: relevance (best match), activity (most active) |
| limit | int (5-100) | 25 | Max results to return (floor: 5) |

### get_user_posts

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| username | str | required | Reddit username without u/ prefix (e.g., "spez", "AutoModerator") |
| sort_by | hot/new/top/controversial | new | Sort user's posts |
| time_filter | hour/day/week/month/year/all | all | Time range for results |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_user_comments

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| username | str | required | Reddit username without u/ prefix (e.g., "spez", "AutoModerator") |
| sort_by | hot/new/top/controversial | new | Sort user's comments |
| time_filter | hour/day/week/month/year/all | all | Time range for results |
| limit | int (10-100) | 25 | Max results to return (floor: 10) |

### get_post_comments

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| subreddit | str | required | Subreddit name without r/ prefix |
| post_id | str | required | Post ID — the alphanumeric ID from search results (e.g., "1abc2de") |
| sort_by | best/top/new/controversial/old/qa | best | Comment sort: best (Reddit algorithm), top (highest score), new (recent), controversial, old (oldest first), qa (Q&A format) |
| limit | int (25-500) | 50 | Max comments to return (floor: 25) |
| depth | int (20-50) | 20 | Reply nesting depth (floor: 20) |
| filter_spam | bool | False | Filter out AutoModerator, bots (*_bot, *Bot, *-bot), [deleted]/[removed], and distinguished (mod/admin) comments |
| min_score | int | 0 | Minimum comment score to include (0 = no filter). Use 3-5 to cut low-quality noise |
| min_length | int | 0 | Minimum comment body length in characters (0 = no filter). Use 20-50 to filter "Thanks!", "Following" |

## Search Tips

### Query Formulation

Reddit search is basic and degrades rapidly with 3+ keywords.

- **Start with 1-2 keywords** — the absolute minimum to describe the topic
- **Add keywords ONLY if first search returns too many irrelevant results** — not preemptively
- **Prefer `search_subreddit` over `search_posts`** — right subreddit + 1 keyword > global + 3 keywords
- **Try synonyms as separate searches** — don't combine into one query
- Avoid long natural-language questions as queries

### sort_by + time_filter Combinations

| Use Case | sort_by | time_filter |
|----------|---------|-------------|
| Proven, high-quality content | top | year |
| Recent experiences/developments | new | month |
| Most-discussed threads | comments | year |
| Currently trending | hot | week |
| Browse trending (no query) | get_hot_posts | — |
| Best posts over a time period | get_top_posts | time_filter=week/month/year |
| Early-rising content | get_rising_posts | — |
| Latest posts (chronological) | get_new_posts | — |
| Find communities for a topic | search_subreddits | sort_by=relevance |
| User's post history | get_user_posts | sort_by=new, time_filter=all |
| Best match for specific question | relevance | all |

### Comment Reading Strategy

- **Always read comments** on top posts — titles are clickbait, real value is in discussion
- Use `sort_by=best` for general reading (Reddit's algorithm)
- Use `sort_by=top` when you want the highest-voted answers
- Use `sort_by=controversial` to see debates and counterpoints
- Use `filter_spam=True` to clean up noisy threads

## Server-Side Guardrails

The server enforces minimum values (floors) and caps. Values below the floor are silently raised.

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

## Known Limitations

- **Integer parameters MUST be numbers, not strings.** `limit=25` is correct, `limit="25"` causes a validation error. Same for `depth`, `min_score`, `min_length`, `context`. Never quote numeric values.
- **Rate limited** (~10 req/min, read-only, no authentication)
- **sort_by options differ:** search tools use relevance/hot/top/new/comments; get_post_comments uses best/top/new/controversial/old/qa
- **Old posts** may have deleted or removed comments — body shows as "[deleted]" or "[removed]"
- **Post body preview** in search results is truncated to 300 characters — use get_post_comments for full text
- **Comment body preview** in get_post_comments is truncated to 500 characters per comment
