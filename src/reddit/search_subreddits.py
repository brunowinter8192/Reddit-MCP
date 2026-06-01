# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.formatting import time_ago
# From client.py: OAuth base, limit cap, cached auth headers, keyword fallback
from src.reddit.client import OAUTH_BASE, MAX_LIMIT, get_read_headers, keyword_fallback


# ORCHESTRATOR
def search_subreddits_workflow(query: str, sort_by: str = "relevance", limit: int = 25) -> list[TextContent]:
    logging.info(f"search_subreddits: query={query}, sort_by={sort_by}, limit={limit}")
    limit = max(limit, 5)
    capped_limit = min(limit, MAX_LIMIT)

    def _fetch(kw_query: str) -> list:
        raw = fetch_subreddit_search(kw_query, sort_by, capped_limit)
        return raw.get("data", {}).get("children", [])

    children, kw_level = keyword_fallback(query, _fetch)
    if kw_level == 0:
        return [TextContent(type="text", text="Empty query — provide 1-3 keywords.")]
    if not children:
        keywords = query.split()[:3]
        return [TextContent(type="text", text=f"No subreddits found for '{keywords[0]}'.")]
    logging.info(f"search_subreddits: keyword_level={kw_level}, found={len(children)}")
    return [TextContent(type="text", text=format_subreddits({"data": {"children": children}}))]


# FUNCTIONS

# Fetch subreddit search results via OAuth
def fetch_subreddit_search(query: str, sort_by: str, limit: int) -> dict:
    url = f"{OAUTH_BASE}/subreddits/search"
    logging.info(f"GET {url}")
    params = {
        "q": query,
        "sort": sort_by,
        "limit": limit,
        "raw_json": 1
    }
    response = requests.get(url, headers=get_read_headers(), params=params)
    response.raise_for_status()
    return response.json()


# Format subreddit search results into readable text
def format_subreddits(raw_data: dict) -> str:
    subreddits = raw_data.get("data", {}).get("children", [])

    if not subreddits:
        return "No subreddits found."

    lines = [f"Found {len(subreddits)} subreddits:\n"]

    for item in subreddits:
        s = item.get("data", {})
        lines.append("---")
        lines.append(f"Name: r/{s.get('display_name', 'N/A')}")
        lines.append(f"Title: {s.get('title', 'N/A')}")
        lines.append(f"Subscribers: {s.get('subscribers') or 0:,}")
        lines.append(f"Created: {time_ago(s.get('created_utc') or 0)}")
        nsfw = " [NSFW]" if s.get("over18") else ""
        lines.append(f"Type: {s.get('subreddit_type', 'public')}{nsfw}")

        description = s.get("public_description", "")
        if description:
            preview = description[:300] + "..." if len(description) > 300 else description
            lines.append(f"Description: {preview}")
        lines.append("")

    return "\n".join(lines)
