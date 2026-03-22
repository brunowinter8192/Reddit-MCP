# INFRASTRUCTURE
import logging
import requests
from mcp.types import TextContent

from src.reddit.client import (
    OAUTH_BASE, get_authenticated_tab, get_token_v2, build_auth_headers,
    ALLOWED_SUBREDDITS,
)


# ORCHESTRATOR
async def reply_to_post_workflow(
    subreddit: str,
    post_id: str,
    text: str,
    confirm: bool = False,
) -> list[TextContent]:
    logging.info(f"reply_to_post: subreddit={subreddit}, post_id={post_id}, confirm={confirm}")
    subreddit_lower = subreddit.lower()
    if subreddit_lower not in ALLOWED_SUBREDDITS:
        logging.warning(f"reply_to_post: blocked subreddit {subreddit}")
        return [TextContent(
            type="text",
            text=f"BLOCKED: r/{subreddit} is not in the allowed subreddit list.\n"
                 f"Allowed: {', '.join(sorted(ALLOWED_SUBREDDITS))}",
        )]

    if not confirm:
        logging.info("reply_to_post: dry-run, confirm=False")
        return [TextContent(
            type="text",
            text=f"DRY RUN — Preview:\n"
                 f"Subreddit: r/{subreddit}\n"
                 f"Post ID: {post_id}\n"
                 f"Comment:\n{text}\n\n"
                 f"Set confirm=True to post.",
        )]

    tab = await get_authenticated_tab()
    token = await get_token_v2(tab)
    result = post_comment(token, post_id, text)
    return [TextContent(type="text", text=format_result(result, subreddit))]


# FUNCTIONS

# Submit comment via Reddit OAuth API
def post_comment(token: str, post_id: str, text: str) -> dict:
    url = f"{OAUTH_BASE}/api/comment"
    logging.info(f"POST {url}")
    headers = build_auth_headers(token)
    data = {
        "thing_id": f"t3_{post_id}",
        "text": text,
        "api_type": "json",
    }
    response = requests.post(url, headers=headers, data=data)
    response.raise_for_status()
    return response.json()


# Format API response into readable output
def format_result(result: dict, subreddit: str) -> str:
    errors = result.get("json", {}).get("errors", [])
    if errors:
        return f"ERROR: {errors}"

    thing = result["json"]["data"]["things"][0]["data"]
    return (
        f"Comment posted successfully.\n"
        f"Author: u/{thing['author']}\n"
        f"Subreddit: r/{subreddit}\n"
        f"Comment ID: {thing['id']}\n"
        f"Permalink: https://reddit.com{thing['permalink']}"
    )
