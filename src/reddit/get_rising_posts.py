# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.formatting import format_posts
# From client.py: Shared read-only API constants
from src.reddit.client import API_BASE, MAX_LIMIT


# ORCHESTRATOR
def get_rising_posts_workflow(subreddit: str, limit: int = 25) -> list[TextContent]:
    logging.info(f"get_rising_posts: subreddit={subreddit}, limit={limit}")
    limit = max(limit, 10)
    raw_data = fetch_rising_posts(subreddit, min(limit, MAX_LIMIT))
    formatted = format_posts(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch rising posts from subreddit listing
def fetch_rising_posts(subreddit: str, limit: int) -> dict:
    url = f"{API_BASE}/r/{subreddit}/rising.json"
    logging.info(f"GET {url}")
    params = {"limit": limit, "raw_json": 1}
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
