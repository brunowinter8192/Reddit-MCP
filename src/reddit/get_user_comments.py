# INFRASTRUCTURE
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
from src.reddit.formatting import format_comments

API_BASE = "https://www.reddit.com"
MAX_LIMIT = 100


# ORCHESTRATOR
def get_user_comments_workflow(username: str, sort_by: str = "new", time_filter: str = "all", limit: int = 25) -> list[TextContent]:
    limit = max(limit, 10)  # Floor: agent can go higher, never lower
    raw_data = fetch_user_comments(username, sort_by, time_filter, min(limit, MAX_LIMIT))
    formatted = format_comments(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch comments by a specific user
def fetch_user_comments(username: str, sort_by: str, time_filter: str, limit: int) -> dict:
    url = f"{API_BASE}/user/{username}/comments.json"
    params = {"sort": sort_by, "t": time_filter, "limit": limit, "raw_json": 1}
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
