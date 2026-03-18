# INFRASTRUCTURE
import requests
from mcp.types import TextContent

from src.reddit.auth import get_headers
# From formatting.py: Transform raw API response into post listing
from src.reddit.formatting import format_posts

API_BASE = "https://www.reddit.com"
MAX_LIMIT = 100


# ORCHESTRATOR
def search_posts_workflow(
    query: str,
    sort_by: str = "relevance",
    time_filter: str = "all",
    limit: int = 25
) -> list[TextContent]:
    limit = max(limit, 10)  # Floor: agent can go higher, never lower
    raw_data = fetch_search_results(query, sort_by, time_filter, min(limit, MAX_LIMIT))
    formatted = format_posts(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch posts from Reddit search API
def fetch_search_results(query: str, sort_by: str, time_filter: str, limit: int) -> dict:
    url = f"{API_BASE}/search.json"
    params = {
        "q": query,
        "sort": sort_by,
        "t": time_filter,
        "limit": limit,
        "type": "link",
        "raw_json": 1
    }
    response = requests.get(url, headers=get_headers(), params=params)
    response.raise_for_status()
    return response.json()
