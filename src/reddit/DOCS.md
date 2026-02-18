# Reddit Module

Reddit API integration for searching posts and retrieving comments.

## API Endpoints

All requests via `https://www.reddit.com` (no OAuth, read-only).

| MCP Tool | HTTP Method | Endpoint | Module |
|----------|-------------|----------|--------|
| search_posts | GET | `/search.json` | search_posts.py |
| search_subreddit | GET | `/r/{subreddit}/search.json` | search_subreddit.py |
| get_post_comments | GET | `/r/{subreddit}/comments/{post_id}.json` | get_post_comments.py |

## Directory Structure

```
src/reddit/
    DOCS.md
    __init__.py
    auth.py
    formatting.py
    search_posts.py
    search_subreddit.py
    get_post_comments.py
```

## Module Documentation

## auth.py

**Purpose:** HTTP header builder for read-only Reddit API requests.
**Input:** Optional REDDIT_USER_AGENT environment variable.
**Output:** Headers dict with User-Agent for API requests.

## formatting.py

**Purpose:** Shared formatting utilities for post data.
**Input:** Raw API response dict.
**Output:** Human-readable text listing of posts.

## search_posts.py

**Purpose:** Global search across all Reddit posts.
**Input:** Query string, sort option, time filter, limit.
**Output:** Formatted text listing of matching posts with metadata.

## search_subreddit.py

**Purpose:** Search within a specific subreddit only.
**Input:** Subreddit name, query string, sort option, time filter, limit.
**Output:** Formatted text listing of matching posts with metadata.

## get_post_comments.py

**Purpose:** Retrieve post details and comment tree.
**Input:** Subreddit, post ID, sort option, limit, depth, filter_spam, min_score, min_length.
**Output:** Formatted text with post content and indented comment tree.

**filter_spam:** Filters AutoModerator, bots (*_bot, *Bot, *-bot), [deleted]/[removed] comments, and distinguished (mod/admin) comments.
**min_score:** Minimum comment score to include (0 = no filter). Filters low-quality noise.
**min_length:** Minimum comment body length in characters (0 = no filter). Filters "Thanks!", "Following" etc.
