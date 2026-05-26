# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.client import API_BASE, COMMENTS_MAX_LIMIT
from src.reddit.formatting import time_ago

DEPTH = 5
MIN_SCORE = 3

SORT_MAP = {
    "best": "confidence",
    "top": "top",
    "new": "new",
    "controversial": "controversial",
    "old": "old",
    "qa": "qa"
}

SPAM_AUTHORS = {"AutoModerator", "[deleted]", "AutoMod"}
SPAM_SUFFIXES = ("_bot", "Bot", "-bot")


# ORCHESTRATOR
def get_post_comments_workflow(
    subreddit: str,
    post_id: str,
    sort_by: str = "best",
    limit: int = 50,
    filter_spam: bool = False,
    min_length: int = 0,
    comment_id: str = "",
    context: int = 0
) -> list[TextContent]:
    logging.info(f"get_post_comments: subreddit={subreddit}, post_id={post_id}, sort_by={sort_by}, limit={limit}")
    limit = max(limit, 25)
    api_sort = SORT_MAP.get(sort_by, "confidence")
    focus_mode = bool(comment_id)
    raw_data = fetch_post_comments(subreddit, post_id, api_sort, min(limit, COMMENTS_MAX_LIMIT), DEPTH, comment_id, context)
    formatted = format_post_with_comments(raw_data, DEPTH, filter_spam, MIN_SCORE, min_length, focus_mode)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Check if comment is spam/bot
def is_spam_comment(comment_data: dict) -> bool:
    author = comment_data.get("author", "")
    body = comment_data.get("body", "")
    distinguished = comment_data.get("distinguished")

    if author in SPAM_AUTHORS:
        return True
    if author.endswith(SPAM_SUFFIXES):
        return True
    if body in ("[removed]", "[deleted]", ""):
        return True
    if distinguished is not None:
        return True

    return False


# Fetch post and comments from Reddit API
def fetch_post_comments(subreddit: str, post_id: str, sort: str, limit: int, depth: int, comment_id: str = "", context: int = 0) -> list:
    url = f"{API_BASE}/r/{subreddit}/comments/{post_id}.json"
    logging.info(f"GET {url}")
    params = {
        "sort": sort,
        "limit": limit,
        "depth": depth,
        "raw_json": 1
    }
    if comment_id:
        params["comment"] = comment_id
        params["context"] = min(context, 8)
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()


# Format post details and comment tree
def format_post_with_comments(raw_data: list, max_depth: int, filter_spam: bool = False, min_score: int = 0, min_length: int = 0, focus_mode: bool = False) -> str:
    if not raw_data or len(raw_data) < 2:
        return "Post not found."

    lines = []

    post_listing = raw_data[0].get("data", {}).get("children", [])
    if post_listing:
        p = post_listing[0].get("data", {})
        lines.append("POST:")
        lines.append(f"Title: {p.get('title', 'N/A')}")
        lines.append(f"Subreddit: r/{p.get('subreddit', 'N/A')}")
        lines.append(f"Author: u/{p.get('author', 'N/A')}")
        lines.append(f"Score: {p.get('score', 0)} | Comments: {p.get('num_comments', 0)} | {time_ago(p.get('created_utc', 0))}")
        lines.append(f"URL: {p.get('url', 'N/A')}")

        selftext = p.get("selftext", "")
        if selftext:
            lines.append(f"\n{selftext}")
        lines.append("")

    comments_listing = raw_data[1].get("data", {}).get("children", [])
    lines.append("---\nCOMMENTS:\n")

    lines.extend(flatten_comments(comments_listing, 0, max_depth, filter_spam, min_score, min_length, focus_mode))

    return "\n".join(lines)


# Recursively flatten comment tree with indentation
def flatten_comments(comments: list, current_depth: int, max_depth: int, filter_spam: bool = False, min_score: int = 0, min_length: int = 0, focus_mode: bool = False) -> list[str]:
    if current_depth > max_depth:
        return []

    lines = []

    for comment in comments:
        if comment.get("kind") != "t1":
            continue

        c = comment.get("data", {})

        if filter_spam and is_spam_comment(c):
            continue

        score = c.get("score", 0)
        body = c.get("body", "")

        if min_score and score < min_score:
            continue

        if min_length and len(body) < min_length:
            continue

        indent = "  " * current_depth
        author = c.get("author", "[deleted]")

        if body:
            body_display = body if focus_mode else (body[:500] + "..." if len(body) > 500 else body)
            lines.append(f"{indent}[{score} | {time_ago(c.get('created_utc', 0))}] u/{author} (id:{c.get('id', '')}):")
            for body_line in body_display.split("\n"):
                lines.append(f"{indent}  {body_line}")
            lines.append("")

        replies = c.get("replies")
        if replies and isinstance(replies, dict):
            reply_children = replies.get("data", {}).get("children", [])
            lines.extend(flatten_comments(reply_children, current_depth + 1, max_depth, filter_spam, min_score, min_length, focus_mode))

    return lines
