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
    min_length: Annotated[int, Field(description="Minimum comment length in characters (filters 'Thanks!', 'Following'). 0 = no filter")] = 0
) -> list[TextContent]:
    """Use when user wants to read a specific post and its discussion. Good for understanding context, reading detailed answers, or exploring community responses."""
    return get_post_comments_workflow(subreddit, post_id, sort_by, limit, depth, filter_spam, min_score, min_length)


if __name__ == "__main__":
    mcp.run()
