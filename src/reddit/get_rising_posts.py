# INFRASTRUCTURE
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.formatting import format_posts

API_BASE = "https://www.reddit.com"
MAX_LIMIT = 100


# ORCHESTRATOR
def get_rising_posts_workflow(subreddit: str, limit: int = 25) -> list[TextContent]:
    limit = max(limit, 10)  # Floor: agent can go higher, never lower
    raw_data = fetch_rising_posts(subreddit, min(limit, MAX_LIMIT))
    formatted = format_posts(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch rising posts from subreddit listing
def fetch_rising_posts(subreddit: str, limit: int) -> dict:
    url = f"{API_BASE}/r/{subreddit}/rising.json"
    params = {"limit": limit, "raw_json": 1}
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
