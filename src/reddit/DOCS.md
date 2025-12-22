# Reddit Module

Reddit API integration for searching posts and retrieving comments.

## auth.py

**Purpose:** HTTP header builder for read-only Reddit API requests.

**Input:** Optional REDDIT_USER_AGENT environment variable.

**Output:** Headers dict with User-Agent for API requests.

### get_headers()
Returns complete headers dict for API requests. Delegates to build_headers().

### build_headers()
Constructs headers with User-Agent from environment or default.

## formatting.py

**Purpose:** Shared formatting utilities for post data.

**Input:** Raw API response dict.

**Output:** Human-readable text listing of posts.

### format_posts()
Transforms raw API response into formatted post listing with title, subreddit, author, score, comments, and text preview.

## search_posts.py

**Purpose:** Global search across all Reddit posts.

**Input:** Query string, sort option, time filter, limit.

**Output:** Formatted text listing of matching posts with metadata.

### search_posts_workflow()
Main orchestrator. Fetches results and formats for MCP response.

### fetch_search_results()
Calls Reddit /search endpoint with type=link restriction.

## search_subreddit.py

**Purpose:** Search within a specific subreddit only.

**Input:** Subreddit name, query string, sort option, time filter, limit.

**Output:** Formatted text listing of matching posts with metadata.

### search_subreddit_workflow()
Main orchestrator. Uses restrict_sr=true to limit to single subreddit.

### fetch_subreddit_search()
Calls Reddit /r/{subreddit}/search endpoint.

## get_post_comments.py

**Purpose:** Retrieve post details and comment tree.

**Input:** Subreddit, post ID, sort option, limit, depth.

**Output:** Formatted text with post content and indented comment tree.

### get_post_comments_workflow()
Main orchestrator. Maps user-friendly sort names to API values.

### fetch_post_comments()
Calls Reddit /r/{subreddit}/comments/{post_id} endpoint.

### format_post_with_comments()
Combines post details with flattened comment tree.

### flatten_comments()
Recursively processes nested comment structure with indentation based on depth.
