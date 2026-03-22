# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.client import (
    OAUTH_BASE, get_authenticated_tab, get_token_v2, build_auth_headers,
)


# ORCHESTRATOR
async def delete_comment_workflow(comment_id: str) -> list[TextContent]:
    logging.info(f"delete_comment: comment_id={comment_id}")
    tab = await get_authenticated_tab()
    token = await get_token_v2(tab)
    delete_comment(token, comment_id)
    return [TextContent(
        type="text",
        text=f"Comment t1_{comment_id} deleted successfully.",
    )]


# FUNCTIONS

# Delete comment via Reddit OAuth API
def delete_comment(token: str, comment_id: str) -> None:
    url = f"{OAUTH_BASE}/api/del"
    logging.info(f"POST {url}")
    headers = build_auth_headers(token)
    data = {"id": f"t1_{comment_id}"}
    response = requests.post(url, headers=headers, data=data)
    response.raise_for_status()
