---
name: reddit-search
---

# Reddit Research — Skill

## CLI Invocation

All tools are invoked via the `reddit-cli` wrapper (installed at `~/.local/bin/reddit-cli`, in PATH):

```
reddit-cli <cmd> [args]
```

### Quick Reference — All 14 Tools

```bash
# Subreddit Discovery
reddit-cli search_subreddits "machine learning"
reddit-cli search_subreddits "rust programming" --sort-by activity

# Post Discovery
reddit-cli search_posts "fastapi authentication" --sort-by top --time-filter year --limit 25
reddit-cli index_subreddits "claude code workflow tips" ClaudeAI ClaudeCode Anthropic claude
reddit-cli get_hot_posts machinelearning --limit 25
reddit-cli get_top_posts python --time-filter month --limit 25
reddit-cli get_rising_posts programming
reddit-cli get_new_posts learnpython --limit 10

# User Research
reddit-cli get_user_posts spez --sort-by new --time-filter all
reddit-cli get_user_comments AutoModerator --sort-by top

# Discussion Deep Dive
reddit-cli get_post_comments python 1abc2de --sort-by best --limit 50 --filter-spam
reddit-cli get_post_comments ClaudeAI 1pvcjfr --min-length 20 --limit 100

# Write Operations (require browser session in ~/.reddit-mcp/session/)
reddit-cli reply_to_post python abc123 "Great post!" --confirm
reddit-cli reply_to_comment python def456 "Thanks!" --confirm
reddit-cli delete_comment ghi789
reddit-cli get_inbox --where inbox --limit 25
```

On error: the CLI prints to stderr and exits non-zero. Write tools require a valid browser session.

## Tools by Category

### Subreddit Discovery

| Tool | Purpose |
|------|---------|
| search_subreddits | Find relevant subreddit communities by topic (subscriber count, description) |

### Post Discovery

| Tool | Purpose |
|------|---------|
| search_posts | Find posts across all of Reddit by keyword |
| index_subreddits | Pre-index posts from N subreddits into RAG for hybrid retrieval (background, ~85s) |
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
2. SEARCH — index_subreddits (background, ~85s) to pre-index, then rag-cli search_hybrid; or search_posts for instant lookup
3. DEEP DIVE — get_post_comments on top results
```

**Skip Discovery when:** User specifies subreddits ("search in r/python") or the community is obvious.

### Search Modes

- **Targeted search** (specific discussion, answer, or experience):
  Use precise, short queries. If communities are known, use `index_subreddits` (background, ~85s) to pre-index, then retrieve with `rag-cli search_hybrid`; use `search_posts` for instant one-shot lookup. Always read comments on top results — titles are clickbait, value is in the discussion.
  1. `index_subreddits` (known subs, background) then `rag-cli search_hybrid`, or `search_posts` for immediate results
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

### index_subreddits

Fan-out post search across N subreddits, dedup crossposts (intra-batch + against entire prior collection), index results into RAG collection `reddit_posts` for hybrid retrieval.

**Background-only.** Indexing takes ~75-100s per typical query (4 subs × 5 posts ≈ 15-20 net-new posts after dedup, ~70-80 chunks at ~1.1s/chunk). Bash auto-sets `run_in_background=true` for this command via a global hook — do NOT wait for the call inline.

| arg | type | default | description |
|---|---|---|---|
| query | str | required | L4-style search terms (post-content-level, not topic-level) |
| subreddits | list[str] | required | One or more subreddit names without r/ prefix (typically 3-5 from prior `search_subreddits` discovery) |

Usage:
```bash
reddit-cli index_subreddits "claude code workflow tips" ClaudeAI ClaudeCode Anthropic claude
```

Retrieve indexed content with:
```bash
rag-cli search_hybrid "claude code workflow tips" reddit_posts
```

The collection is persistent and grows across invocations. Cross-batch dedup ensures the same post (by ID) or same content (by title-hash) is never indexed twice. Output summary reports net-new count, dedup drops by reason, and current collection size.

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

## Workflow (MANDATORY)

Goal: Find 5-10 relevant threads AND explain what's actually being discussed (based on comments, not just titles). Filter for ACTIONABLE content (tutorials, how-tos, workflows, tips).

### Step 0: Discover (optional)

If the task does NOT specify subreddits, use `search_subreddits` first to find relevant communities. Pick the top 3-5 by subscriber count and relevance.

### Phase 1: Search — COLLECT POSTS

Use `search_posts` for broad search. For known communities, pre-index with `index_subreddits` (background, ~85s) then retrieve with `rag-cli search_hybrid`. Try 2-3 query variations (synonyms, different abstraction levels).

Listing tools when no search query is needed:
- `get_hot_posts` — currently trending posts
- `get_top_posts` — highest-scoring posts over a time period
- `get_rising_posts` — posts gaining traction early
- `get_new_posts` — most recent posts (fresh content)
- `get_user_posts` — all posts by a specific user

**Subreddit Coverage:** If the task prompt lists specific subreddits, search ALL of them — not just the ones that appear in broad search results. Use `index_subreddits` for all named subreddits in one call, then retrieve with `rag-cli search_hybrid`.

**Phase 1 ends with an explicit checkpoint.** Before moving to Phase 2, output:
```
PHASE 1 COMPLETE — RELEVANT POSTS:
1. r/<subreddit> | <post_id> | Score: <N> | Comments: <N> | <title>
2. r/<subreddit> | <post_id> | Score: <N> | Comments: <N> | <title>
...
Total: N posts to read comments for.
```
This list drives Phase 2. No post gets skipped.

### Phase 2: Read Comments — MANDATORY FOR ALL POSTS IN PHASE 1 LIST

For EVERY post in the Phase 1 list:
- Call `get_post_comments(subreddit=X, post_id=Y, filter_spam=True, min_score=3)`
- The server enforces a minimum of 25 comments at depth 5 — no need to set these manually
- NEVER skip a post because it "seems off-topic" or "probably won't add value" — read it
- Work through the list top to bottom, one call per post

### Phase 3: Synthesize

Write 1-2 sentences per URL that capture:
- What the post is about
- What the comments reveal (bugs? praise? alternatives? caveats?)

## Report Format

**Every result MUST include explicit `Subreddit` and `Post ID` fields.** These are required for verification via `get_post_comments(subreddit="X", post_id="Y")`. Without these fields, the output is useless.

**URL field:** Always the Reddit post URL — constructed from Subreddit and Post ID: `https://www.reddit.com/r/<Subreddit>/comments/<Post ID>/`. Never a URL found within the post content (e.g., a HuggingFace link shared in the post). The URL field is for the Reddit thread, not for what the thread links to.

```
**Results:**

1. Subreddit: python | Post ID: 1abc2de
   Score: 257 | Comments: 103
   Title: How I set up FastAPI auth
   Summary: Tutorial for JWT auth. Comments warn about token refresh bug in v0.95. Alternative: use authlib instead.
   URL: https://www.reddit.com/r/python/comments/1abc2de/

2. Subreddit: webdev | Post ID: 2xyz3fg
   Score: 89 | Comments: 42
   Title: API auth comparison 2025
   Summary: Compares JWT vs session auth. Community consensus: sessions for web apps, JWT for mobile/API-only.
   URL: https://www.reddit.com/r/webdev/comments/2xyz3fg/

[5-10 results total]

**Queries used:** "fastapi auth", "python api authentication", "jwt tutorial python"
**Subreddits searched:** python, FastAPI, webdev
```

### GOOD (structured, verifiable, insightful):
```
1. Subreddit: ClaudeAI | Post ID: 1pvcjfr
   Score: 257 | Comments: 103
   Title: LSP Plugin for Claude Code
   Summary: LSP for code navigation. Currently buggy (GitHub #13952). Post criticized as "AI slop" but feature itself is interesting when it works.
   URL: https://www.reddit.com/r/ClaudeAI/comments/1pvcjfr/
```

### BAD (no structured fields, no insight):
```
1. https://www.reddit.com/r/ClaudeAI/comments/1pvcjfr/
   - Score: 257 | Comments: 103
   - Learn about LSP integration in Claude Code.
```
The bad example has no separate Subreddit/Post ID fields and just rephrases the title without community insight.

## Content Filter

**EXCLUDE threads about:**
- Pure announcements ("X is now available")
- Incidents/bugs/complaints ("X deleted my files")
- Memes/jokes/shitposts
- News without actionable content
- Drama/controversy

**INCLUDE only:**
- Tutorials/How-Tos
- Workflows to replicate
- Features to try out
- Tips/Tricks/Best Practices
- Comparisons with actionable conclusions

## Query Rules (CRITICAL)

Reddit search degrades rapidly with 3+ keywords. Follow this order:

1. **Start with 1-2 words** — the core topic keyword(s) only
2. **For known subreddits: pre-index with `index_subreddits` (background, ~85s), retrieve later with `rag-cli search_hybrid "<query>" reddit_posts`. For instant one-shot lookup without RAG: `search_posts` with focused keywords.**
3. **Only add keywords if too many irrelevant results** — not preemptively
4. **Try synonyms as separate searches** — don't combine them into one query

**The pattern:** Short query + right subreddit > long query + global search

## Search Tips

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

## Guidelines

- **Read comments**: The real value is in comments, not just post titles
- **Distill, don't list**: 1-2 sentences, not a comment-by-comment breakdown
- **Be honest**: If a post is hyped but comments are negative, say so
- **Note caveats**: Bugs, limitations, "works only if..." from comments
- **Check dates**: Old posts may have outdated information
- **Note vote counts**: High scores indicate community agreement

## Server-Side Guardrails

The server enforces minimum values (floors) and caps. Values below the floor are silently raised.

| Tool | Parameter | Floor | Cap |
|------|-----------|-------|-----|
| search_posts | limit | 10 | 100 |
| index_subreddits | — | — | — (all params hardcoded: limit=5, sort=relevance) |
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
