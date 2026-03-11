# Reddit Module

Reddit API integration for searching, browsing, and commenting.

## API Endpoints

### Read (no OAuth, via `https://www.reddit.com`)

| MCP Tool | HTTP Method | Endpoint | Module |
|----------|-------------|----------|--------|
| search_posts | GET | `/search.json` | search_posts.py |
| search_subreddit | GET | `/r/{subreddit}/search.json` | search_subreddit.py |
| get_post_comments | GET | `/r/{subreddit}/comments/{post_id}.json` | get_post_comments.py |
| get_hot_posts | GET | `/r/{subreddit}/hot.json` | get_hot_posts.py |
| get_top_posts | GET | `/r/{subreddit}/top.json` | get_top_posts.py |
| get_rising_posts | GET | `/r/{subreddit}/rising.json` | get_rising_posts.py |
| get_new_posts | GET | `/r/{subreddit}/new.json` | get_new_posts.py |
| get_user_posts | GET | `/user/{username}/submitted.json` | get_user_posts.py |
| get_user_comments | GET | `/user/{username}/comments.json` | get_user_comments.py |
| search_subreddits | GET | `/subreddits/search.json` | search_subreddits.py |

### Write (OAuth Bearer via `https://oauth.reddit.com`, browser session auth)

| MCP Tool | HTTP Method | Endpoint | Module |
|----------|-------------|----------|--------|
| reply_to_post | POST | `/api/comment` | reply_to_post.py |
| reply_to_comment | POST | `/api/comment` | reply_to_comment.py |
| delete_comment | POST | `/api/del` | delete_comment.py |
| get_inbox | GET | `/message/{where}` | get_inbox.py |

## Directory Structure

```
src/reddit/
    DOCS.md
    __init__.py
    auth.py
    browser.py
    client.py
    formatting.py
    search_posts.py
    search_subreddit.py
    get_post_comments.py
    get_hot_posts.py
    get_top_posts.py
    get_rising_posts.py
    get_new_posts.py
    get_user_posts.py
    search_subreddits.py
    reply_to_post.py
    reply_to_comment.py
    delete_comment.py
    get_user_comments.py
    get_inbox.py
```

## Module Documentation

## auth.py

**Purpose:** HTTP header builder for read-only Reddit API requests.
**Input:** Optional REDDIT_USER_AGENT environment variable.
**Output:** Headers dict with User-Agent for API requests.

## browser.py

**Purpose:** Browser session management via pydoll (Chrome automation). Handles login persistence and anti-detection.
**Input:** REDDIT_HEADED environment variable (optional, shows browser window when set).
**Output:** Authenticated browser tab with persistent session in `~/.reddit-mcp/session/`.

## client.py

**Purpose:** Shared auth utilities for write operations. Extracts OAuth Bearer token from browser cookies.
**Input:** Authenticated browser tab.
**Output:** token_v2 (Bearer token) and auth headers for `oauth.reddit.com` API calls.

## formatting.py

**Purpose:** Shared formatting utilities for post data.
**Input:** Raw API response dict.
**Output:** Human-readable text listing of posts with relative timestamps and crosspost deduplication.

**time_ago:** Converts `created_utc` (Unix float) to relative time string (e.g., `2h ago`, `3d ago`, `1y ago`). Used by both search and comments output.
**dedup_posts:** Groups posts by `(title, author)`, keeps highest-scoring post per group. Duplicates shown as `(also in: r/X, r/Y)` annotation on the subreddit line. Header shows count of removed duplicates.
**format_comments:** Formats user comment listings with body (truncated 300 chars), score, subreddit, link_title, permalink, relative timestamp.
**format_messages:** Formats inbox/message listings with unread/read status, message type (kind), author, dest, subject, subreddit, context permalink, body (truncated 300 chars).

## search_posts.py

**Purpose:** Global search across all Reddit posts.
**Input:** Query string, sort option, time filter, limit.
**Output:** Formatted text listing of matching posts with metadata.

## search_subreddit.py

**Purpose:** Search within a specific subreddit only.
**Input:** Subreddit name, query string, sort option, time filter, limit.
**Output:** Formatted text listing of matching posts with metadata.

## get_hot_posts.py

**Purpose:** Fetch currently trending posts from a subreddit (no search query needed).
**Input:** Subreddit name, limit.
**Output:** Formatted text listing of hot posts with metadata.

## get_top_posts.py

**Purpose:** Fetch highest-scoring posts from a subreddit over a specific time period.
**Input:** Subreddit name, time filter (hour/day/week/month/year/all), limit.
**Output:** Formatted text listing of top posts with metadata.

## get_rising_posts.py

**Purpose:** Fetch posts gaining traction early in a subreddit (real-time, no time filter).
**Input:** Subreddit name, limit.
**Output:** Formatted text listing of rising posts with metadata.

## get_new_posts.py

**Purpose:** Fetch the most recent posts from a subreddit (chronological, no search query).
**Input:** Subreddit name, limit.
**Output:** Formatted text listing of newest posts with metadata.

## get_user_posts.py

**Purpose:** Fetch all submitted posts by a specific Reddit user.
**Input:** Username, sort option, time filter, limit.
**Output:** Formatted text listing of user's posts with metadata.

## search_subreddits.py

**Purpose:** Search for subreddit communities by topic (name, title, description).
**Input:** Query string, sort option (relevance/activity), limit.
**Output:** Formatted text listing of matching subreddits with subscriber count, description, and creation date.

## get_post_comments.py

**Purpose:** Retrieve post details and comment tree. Supports focus mode for single comment threads.
**Input:** Subreddit, post ID, sort option, limit, depth, filter_spam, min_score, min_length, comment_id (optional), context (optional).
**Output:** Formatted text with post content (incl. relative timestamp) and indented comment tree with `[score | time] u/Author:` format. Comment bodies truncated at 500 chars in overview mode, full text in focus mode (when comment_id is set).

**Focus mode:** When `comment_id` is set (ID36 of a comment), the API returns only that comment and its reply chain. No truncation applied. `context` (0-8) controls how many parent comments are shown.

**filter_spam:** Filters AutoModerator, bots (*_bot, *Bot, *-bot), [deleted]/[removed] comments, and distinguished (mod/admin) comments.
**min_score:** Minimum comment score to include (0 = no filter). Filters low-quality noise.
**min_length:** Minimum comment body length in characters (0 = no filter). Filters "Thanks!", "Following" etc.

## reply_to_post.py

**Purpose:** Post a comment on a Reddit post via OAuth API.
**Input:** Subreddit, post ID, comment text, confirm flag (dry-run default).
**Output:** Success info with comment ID and permalink, or dry-run preview.

**Subreddit whitelist:** Only allows commenting in predefined tech subreddits. Blocked subreddits return error with allowed list.
**Dry-run default:** confirm=False returns preview without posting. confirm=True posts the comment.

## get_user_comments.py

**Purpose:** Fetch all comments by a specific Reddit user.
**Input:** Username, sort option, time filter, limit.
**Output:** Formatted text listing of user's comments with body, score, subreddit, parent post title, and permalink.

## reply_to_comment.py

**Purpose:** Reply to a specific comment via OAuth API.
**Input:** Subreddit, comment ID, reply text, confirm flag (dry-run default).
**Output:** Success info with comment ID and permalink, or dry-run preview.

**Subreddit whitelist:** Same as reply_to_post.py. Only allows replying in predefined tech subreddits.
**thing_id prefix:** Uses `t1_{comment_id}` (comment) instead of `t3_{post_id}` (post). Same `/api/comment` endpoint.

## get_inbox.py

**Purpose:** Fetch Reddit inbox messages (comment replies, DMs, mentions) via OAuth API.
**Input:** Where (inbox/unread/sent), limit.
**Output:** Formatted text listing of messages with read/unread status, author, subject, body, and context link.

## delete_comment.py

**Purpose:** Delete own comment via OAuth API.
**Input:** Comment ID.
**Output:** Success confirmation.
