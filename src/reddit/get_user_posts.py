# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.formatting import format_posts
# From client.py: Shared read-only API constants
from src.reddit.client import API_BASE, MAX_LIMIT


# ORCHESTRATOR
def get_user_posts_workflow(username: str, sort_by: str = "new", time_filter: str = "all", limit: int = 25) -> list[TextContent]:
    logging.info(f"get_user_posts: username={username}, sort_by={sort_by}, time_filter={time_filter}, limit={limit}")
    limit = max(limit, 10)
    raw_data = fetch_user_posts(username, sort_by, time_filter, min(limit, MAX_LIMIT))
    formatted = format_posts(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch submitted posts by a specific user
def fetch_user_posts(username: str, sort_by: str, time_filter: str, limit: int) -> dict:
    url = f"{API_BASE}/user/{username}/submitted.json"
    logging.info(f"GET {url}")
    params = {"sort": sort_by, "t": time_filter, "type": "links", "limit": limit, "raw_json": 1}
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
