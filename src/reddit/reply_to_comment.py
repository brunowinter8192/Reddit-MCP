# INFRASTRUCTURE
import requests
from mcp.types import TextContent

from src.reddit.client import (
    OAUTH_BASE, get_authenticated_tab, get_token_v2, build_auth_headers,
)

ALLOWED_SUBREDDITS = {
    "machinelearning",
    "artificial",
    "localllama",
    "langchain",
    "webscraping",
    "scrapy",
    "selenium",
    "playwright",
    "learnmachinelearning",
    "deeplearning",
    "datascience",
    "algotrading",
    "quantfinance",
    "rag",
    "vectordatabase",
    "postgresql",
    "python",
    "learnpython",
    "django",
    "fastapi",
    "selfhosted",
    "homelab",
    "ollama",
    "openai",
    "claudeai",
    "chatgpt",
    "stablediffusion",
    "claudecode",
}


# ORCHESTRATOR
async def reply_to_comment_workflow(
    subreddit: str,
    comment_id: str,
    text: str,
    confirm: bool = False,
) -> list[TextContent]:
    subreddit_lower = subreddit.lower()
    if subreddit_lower not in ALLOWED_SUBREDDITS:
        return [TextContent(
            type="text",
            text=f"BLOCKED: r/{subreddit} is not in the allowed subreddit list.\n"
                 f"Allowed: {', '.join(sorted(ALLOWED_SUBREDDITS))}",
        )]

    if not confirm:
        return [TextContent(
            type="text",
            text=f"DRY RUN — Preview:\n"
                 f"Subreddit: r/{subreddit}\n"
                 f"Reply to comment: {comment_id}\n"
                 f"Comment:\n{text}\n\n"
                 f"Set confirm=True to post.",
        )]

    tab = await get_authenticated_tab()
    token = await get_token_v2(tab)
    result = post_reply(token, comment_id, text)
    return [TextContent(type="text", text=format_result(result, subreddit))]


# FUNCTIONS

# Submit reply to a comment via Reddit OAuth API
def post_reply(token: str, comment_id: str, text: str) -> dict:
    url = f"{OAUTH_BASE}/api/comment"
    headers = build_auth_headers(token)
    data = {
        "thing_id": f"t1_{comment_id}",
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
        f"Reply posted successfully.\n"
        f"Author: u/{thing['author']}\n"
        f"Subreddit: r/{subreddit}\n"
        f"Comment ID: {thing['id']}\n"
        f"Permalink: https://reddit.com{thing['permalink']}"
    )
