# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.client import (
    OAUTH_BASE, INBOX_MAX_LIMIT, get_authenticated_tab, get_token_v2, build_auth_headers,
)
from src.reddit.formatting import format_messages


# ORCHESTRATOR
async def get_inbox_workflow(where: str = "inbox", limit: int = 25) -> list[TextContent]:
    logging.info(f"get_inbox: where={where}, limit={limit}")
    tab = await get_authenticated_tab()
    token = await get_token_v2(tab)
    limit = max(limit, 10)
    raw_data = fetch_messages(token, where, min(limit, INBOX_MAX_LIMIT))
    formatted = format_messages(raw_data)
    return [TextContent(type="text", text=formatted)]


# FUNCTIONS

# Fetch messages from inbox/unread/sent
def fetch_messages(token: str, where: str, limit: int) -> dict:
    url = f"{OAUTH_BASE}/message/{where}"
    logging.info(f"GET {url}")
    headers = build_auth_headers(token)
    params = {"limit": limit, "raw_json": 1}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()
