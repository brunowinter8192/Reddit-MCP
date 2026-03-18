# INFRASTRUCTURE
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.formatting import format_posts

API_BASE = "https://www.reddit.com"
MAX_LIMIT = 100


# ORCHESTRATOR
def get_top_posts_workflow(subreddit: str, time_filter: str = "week", limit: int = 25) -> list[TextContent]:
    limit = max(limit, 10)  # Floor: agent can go higher, never lower
    raw_data = fetch_top_posts(subreddit, time_filter, min(limit, MAX_LIMIT))
    formatted = format_posts(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch top posts from subreddit by time period
def fetch_top_posts(subreddit: str, time_filter: str, limit: int) -> dict:
    url = f"{API_BASE}/r/{subreddit}/top.json"
    params = {"t": time_filter, "limit": limit, "raw_json": 1}
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
