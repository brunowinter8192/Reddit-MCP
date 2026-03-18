# INFRASTRUCTURE
from typing import Literal
from fastmcp import FastMCP
from dotenv import load_dotenv
from mcp.types import TextContent

load_dotenv()

from src.reddit.search_posts import search_posts_workflow
from src.reddit.search_subreddit import search_subreddit_workflow
from src.reddit.get_post_comments import get_post_comments_workflow
from src.reddit.get_hot_posts import get_hot_posts_workflow
from src.reddit.get_top_posts import get_top_posts_workflow
from src.reddit.get_new_posts import get_new_posts_workflow
from src.reddit.get_rising_posts import get_rising_posts_workflow
from src.reddit.get_user_posts import get_user_posts_workflow
from src.reddit.search_subreddits import search_subreddits_workflow
from src.reddit.reply_to_post import reply_to_post_workflow
from src.reddit.reply_to_comment import reply_to_comment_workflow
from src.reddit.delete_comment import delete_comment_workflow
from src.reddit.get_user_comments import get_user_comments_workflow
from src.reddit.get_inbox import get_inbox_workflow

mcp = FastMCP("Reddit")


# TOOLS

@mcp.tool
def search_posts(
    query: str,
    sort_by: Literal["relevance", "hot", "top", "new", "comments"] = "relevance",
    time_filter: Literal["hour", "day", "week", "month", "year", "all"] = "all",
    limit: int = 25
) -> list[TextContent]:
    """Search Reddit posts."""
    return search_posts_workflow(query, sort_by, time_filter, limit)


@mcp.tool
def search_subreddit(
    subreddit: str,
    query: str,
    sort_by: Literal["relevance", "hot", "top", "new", "comments"] = "relevance",
    time_filter: Literal["hour", "day", "week", "month", "year", "all"] = "all",
    limit: int = 25
) -> list[TextContent]:
    """Search within a subreddit."""
    return search_subreddit_workflow(subreddit, query, sort_by, time_filter, limit)


@mcp.tool
def get_post_comments(
    subreddit: str,
    post_id: str,
    sort_by: Literal["best", "top", "new", "controversial", "old", "qa"] = "best",
    limit: int = 50,
    depth: int = 3,
    filter_spam: bool = False,
    min_score: int = 0,
    min_length: int = 0,
    comment_id: str = "",
    context: int = 0
) -> list[TextContent]:
    """Read post and comment tree."""
    return get_post_comments_workflow(subreddit, post_id, sort_by, limit, depth, filter_spam, min_score, min_length, comment_id, context)


@mcp.tool
def get_hot_posts(subreddit: str, limit: int = 25) -> list[TextContent]:
    """Trending posts in a subreddit."""
    return get_hot_posts_workflow(subreddit, limit)


@mcp.tool
def get_top_posts(
    subreddit: str,
    time_filter: Literal["hour", "day", "week", "month", "year", "all"] = "week",
    limit: int = 25
) -> list[TextContent]:
    """Top-scored posts in a subreddit."""
    return get_top_posts_workflow(subreddit, time_filter, limit)


@mcp.tool
def get_rising_posts(subreddit: str, limit: int = 25) -> list[TextContent]:
    """Rising posts in a subreddit."""
    return get_rising_posts_workflow(subreddit, limit)


@mcp.tool
def get_new_posts(subreddit: str, limit: int = 25) -> list[TextContent]:
    """Newest posts in a subreddit."""
    return get_new_posts_workflow(subreddit, limit)


@mcp.tool
def search_subreddits(
    query: str,
    sort_by: Literal["relevance", "activity"] = "relevance",
    limit: int = 25
) -> list[TextContent]:
    """Find subreddit communities."""
    return search_subreddits_workflow(query, sort_by, limit)


@mcp.tool
def get_user_posts(
    username: str,
    sort_by: Literal["hot", "new", "top", "controversial"] = "new",
    time_filter: Literal["hour", "day", "week", "month", "year", "all"] = "all",
    limit: int = 25
) -> list[TextContent]:
    """Posts by a Reddit user."""
    return get_user_posts_workflow(username, sort_by, time_filter, limit)


@mcp.tool
async def reply_to_post(
    subreddit: str,
    post_id: str,
    text: str,
    confirm: bool = False
) -> list[TextContent]:
    """Reply to a Reddit post."""
    return await reply_to_post_workflow(subreddit, post_id, text, confirm)


@mcp.tool
async def delete_comment(comment_id: str) -> list[TextContent]:
    """Delete own comment."""
    return await delete_comment_workflow(comment_id)


@mcp.tool
def get_user_comments(
    username: str,
    sort_by: Literal["hot", "new", "top", "controversial"] = "new",
    time_filter: Literal["hour", "day", "week", "month", "year", "all"] = "all",
    limit: int = 25
) -> list[TextContent]:
    """Comments by a Reddit user."""
    return get_user_comments_workflow(username, sort_by, time_filter, limit)


@mcp.tool
async def reply_to_comment(
    subreddit: str,
    comment_id: str,
    text: str,
    confirm: bool = False
) -> list[TextContent]:
    """Reply to a Reddit comment."""
    return await reply_to_comment_workflow(subreddit, comment_id, text, confirm)


@mcp.tool
async def get_inbox(
    where: Literal["inbox", "unread", "sent"] = "inbox",
    limit: int = 25
) -> list[TextContent]:
    """Check Reddit inbox."""
    return await get_inbox_workflow(where, limit)


if __name__ == "__main__":
    mcp.run()
