# INFRASTRUCTURE
from typing import Annotated, Literal
from fastmcp import FastMCP
from pydantic import Field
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
    query: Annotated[str, Field(description="Search query (e.g., 'python async programming')")],
    sort_by: Annotated[
        Literal["relevance", "hot", "top", "new", "comments"],
        Field(description="Sort by: relevance (best match), hot (trending), top (highest score), new (recent), comments (most discussed)")
    ] = "relevance",
    time_filter: Annotated[
        Literal["hour", "day", "week", "month", "year", "all"],
        Field(description="Time range: hour, day, week, month, year, or all (no limit)")
    ] = "all",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to find Reddit discussions, opinions, or experiences on a topic. Good for research, troubleshooting, finding community recommendations."""
    return search_posts_workflow(query, sort_by, time_filter, limit)


@mcp.tool
def search_subreddit(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'learnprogramming')")],
    query: Annotated[str, Field(description="Search query within the subreddit")],
    sort_by: Annotated[
        Literal["relevance", "hot", "top", "new", "comments"],
        Field(description="Sort by: relevance (best match), hot (trending), top (highest score), new (recent), comments (most discussed)")
    ] = "relevance",
    time_filter: Annotated[
        Literal["hour", "day", "week", "month", "year", "all"],
        Field(description="Time range: hour, day, week, month, year, or all (no limit)")
    ] = "all",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to search within a specific community. Good for finding focused discussions, subreddit-specific advice, or community resources."""
    return search_subreddit_workflow(subreddit, query, sort_by, time_filter, limit)


@mcp.tool
def get_post_comments(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix")],
    post_id: Annotated[str, Field(description="Reddit post ID (e.g., '1abc2de' from search results)")],
    sort_by: Annotated[
        Literal["best", "top", "new", "controversial", "old", "qa"],
        Field(description="Sort comments by: best (Reddit algorithm), top (highest score), new (recent), controversial, old (oldest first), qa (Q&A format)")
    ] = "best",
    limit: Annotated[int, Field(description="Max comments to return (1-500)")] = 50,
    depth: Annotated[int, Field(description="Reply nesting depth (1-10)")] = 3,
    filter_spam: Annotated[bool, Field(description="Filter out bot/AutoMod comments")] = False,
    min_score: Annotated[int, Field(description="Minimum comment score to include (filters low-quality). 0 = no filter")] = 0,
    min_length: Annotated[int, Field(description="Minimum comment length in characters (filters 'Thanks!', 'Following'). 0 = no filter")] = 0,
    comment_id: Annotated[str, Field(description="ID36 of a specific comment to focus on (e.g., 'o9ore6w'). Shows full comment text + reply chain without truncation")] = "",
    context: Annotated[int, Field(description="Number of parent comments to show when using comment_id (0-8)")] = 0
) -> list[TextContent]:
    """Use when user wants to read a specific post and its discussion. Good for understanding context, reading detailed answers, or exploring community responses. Use comment_id to focus on a single comment thread with full text."""
    return get_post_comments_workflow(subreddit, post_id, sort_by, limit, depth, filter_spam, min_score, min_length, comment_id, context)


@mcp.tool
def get_hot_posts(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to see what's currently trending in a subreddit without a specific search query. Good for discovering popular discussions, getting a pulse on community activity, or browsing current topics."""
    return get_hot_posts_workflow(subreddit, limit)


@mcp.tool
def get_top_posts(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    time_filter: Annotated[
        Literal["hour", "day", "week", "month", "year", "all"],
        Field(description="Time period: hour (last 60min), day (last 24h), week (last 7d), month (last 30d), year (last 365d), all (all time)")
    ] = "week",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants the highest-scoring posts from a subreddit over a specific time period. Good for finding best content, popular tutorials, landmark discussions, or all-time classics."""
    return get_top_posts_workflow(subreddit, time_filter, limit)


@mcp.tool
def get_rising_posts(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to discover posts gaining traction early. Good for finding emerging discussions, new content before it goes viral, or early-stage community reactions."""
    return get_rising_posts_workflow(subreddit, limit)


@mcp.tool
def get_new_posts(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to see the most recent posts in a subreddit. Good for monitoring new discussions, catching fresh content before it trends, or tracking recent activity."""
    return get_new_posts_workflow(subreddit, limit)


@mcp.tool
def search_subreddits(
    query: Annotated[str, Field(description="Search query to find subreddits (e.g., 'machine learning', 'rust programming')")],
    sort_by: Annotated[
        Literal["relevance", "activity"],
        Field(description="Sort by: relevance (best match), activity (most active)")
    ] = "relevance",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to find relevant subreddit communities for a topic. Good for discovering where discussions happen, finding niche communities, or identifying the best subreddit to search in."""
    return search_subreddits_workflow(query, sort_by, limit)


@mcp.tool
def get_user_posts(
    username: Annotated[str, Field(description="Reddit username without u/ prefix (e.g., 'spez', 'AutoModerator')")],
    sort_by: Annotated[
        Literal["hot", "new", "top", "controversial"],
        Field(description="Sort by: hot (trending), new (most recent), top (highest score), controversial (divisive)")
    ] = "new",
    time_filter: Annotated[
        Literal["hour", "day", "week", "month", "year", "all"],
        Field(description="Time range: hour, day, week, month, year, or all (no limit)")
    ] = "all",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to see all posts by a specific Reddit user. Good for researching a user's contributions, finding an author's other work, or tracking a developer's posting history."""
    return get_user_posts_workflow(username, sort_by, time_filter, limit)


@mcp.tool
async def reply_to_post(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    post_id: Annotated[str, Field(description="Reddit post ID (e.g., '1abc2de' from search results)")],
    text: Annotated[str, Field(description="Comment text in markdown format")],
    confirm: Annotated[bool, Field(description="False = dry run (preview only), True = actually post the comment")] = False
) -> list[TextContent]:
    """Use when user wants to post a comment on a Reddit post. Only works in whitelisted tech subreddits. Default is dry-run mode (preview) — set confirm=True to actually post."""
    return await reply_to_post_workflow(subreddit, post_id, text, confirm)


@mcp.tool
async def delete_comment(
    comment_id: Annotated[str, Field(description="Comment ID to delete (e.g., 'o9rkt43' from reply_to_post results)")]
) -> list[TextContent]:
    """Use when user wants to delete their own comment. Only for fixing mistakes (typos, wrong post). Safety net only."""
    return await delete_comment_workflow(comment_id)


@mcp.tool
def get_user_comments(
    username: Annotated[str, Field(description="Reddit username without u/ prefix (e.g., 'spez', 'AutoModerator')")],
    sort_by: Annotated[
        Literal["hot", "new", "top", "controversial"],
        Field(description="Sort by: hot (trending), new (most recent), top (highest score), controversial (divisive)")
    ] = "new",
    time_filter: Annotated[
        Literal["hour", "day", "week", "month", "year", "all"],
        Field(description="Time range: hour, day, week, month, year, or all (no limit)")
    ] = "all",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to see comments by a specific Reddit user. Good for checking own comment visibility, reviewing comment history, monitoring replies to own comments, or researching a user's discussion style."""
    return get_user_comments_workflow(username, sort_by, time_filter, limit)


@mcp.tool
async def reply_to_comment(
    subreddit: Annotated[str, Field(description="Subreddit name without r/ prefix (e.g., 'python', 'machinelearning')")],
    comment_id: Annotated[str, Field(description="Comment ID36 to reply to (e.g., 'mf5yekr' from get_post_comments or get_user_comments)")],
    text: Annotated[str, Field(description="Reply text in markdown format")],
    confirm: Annotated[bool, Field(description="False = dry run (preview only), True = actually post the reply")] = False
) -> list[TextContent]:
    """Use when user wants to reply to a specific comment in a Reddit thread. Only works in whitelisted tech subreddits. Default is dry-run mode (preview) — set confirm=True to actually post."""
    return await reply_to_comment_workflow(subreddit, comment_id, text, confirm)


@mcp.tool
async def get_inbox(
    where: Annotated[
        Literal["inbox", "unread", "sent"],
        Field(description="Which messages: inbox (all received), unread (new only), sent (sent by you)")
    ] = "inbox",
    limit: Annotated[int, Field(description="Max results to return (1-100)")] = 25
) -> list[TextContent]:
    """Use when user wants to check their Reddit inbox for comment replies, direct messages, or mentions. Good for monitoring responses to posted comments, tracking conversations, or checking unread notifications."""
    return await get_inbox_workflow(where, limit)


if __name__ == "__main__":
    mcp.run()
