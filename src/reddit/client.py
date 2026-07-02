# INFRASTRUCTURE
import asyncio
import base64
import json
import logging
import time
from pathlib import Path

# From browser.py: Chrome session lifecycle — get tab, ensure login, close browser
from src.reddit.browser import get_browser_tab, ensure_logged_in, close_browser

OAUTH_BASE       = "https://oauth.reddit.com"
USER_AGENT       = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
MAX_LIMIT        = 100
TOKEN_CACHE_PATH = Path.home() / ".reddit-cli" / "token_cache.json"
TOKEN_MARGIN_S   = 300


# FUNCTIONS

# Get authenticated browser tab (ready for API calls)
async def get_authenticated_tab():
    tab = await get_browser_tab()
    await ensure_logged_in(tab)
    return tab


# Extract token_v2 (Bearer token) from browser cookies
async def get_token_v2(tab) -> str:
    cookies = await tab.get_cookies()
    for cookie in cookies:
        if cookie.get("name") == "token_v2":
            return cookie.get("value", "")
    raise ValueError("token_v2 cookie not found — not logged in?")


# Build auth headers for Reddit OAuth API
def build_auth_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "User-Agent": USER_AGENT,
    }


# Return cached Bearer token, minting fresh via headed Chrome if expired or missing
def get_read_token() -> str:
    if TOKEN_CACHE_PATH.exists():
        try:
            data  = json.loads(TOKEN_CACHE_PATH.read_text())
            token = data.get("token", "")
            if token:
                segment = token.split(".")[1]
                segment += "=" * (-len(segment) % 4)
                exp = json.loads(base64.b64decode(segment)).get("exp", 0)
                if exp - time.time() > TOKEN_MARGIN_S:
                    logging.info(f"client: token cache hit, exp in {int(exp - time.time())}s")
                    return token
                logging.info("client: cached token expired, minting fresh")
        except Exception as exc:
            logging.warning(f"client: cache read failed: {exc}, minting fresh")
    token = asyncio.run(_mint_token())
    TOKEN_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    TOKEN_CACHE_PATH.write_text(json.dumps({"token": token, "minted_at": time.time()}))
    logging.info("client: token minted and cached")
    return token


# Return Bearer auth headers using cached token
def get_read_headers() -> dict:
    return build_auth_headers(get_read_token())


# Mint token via headed Chrome browser session
async def _mint_token() -> str:
    try:
        tab = await get_authenticated_tab()
        return await get_token_v2(tab)
    finally:
        await close_browser()


# Cap query at 3 keywords; retry with fewer on 0 results; return (results, kw_level=0 if empty)
def keyword_fallback(query: str, fetch_fn) -> tuple[list, int]:
    keywords = query.split()[:3]
    if not keywords:
        return [], 0
    for k in range(len(keywords), 0, -1):
        results = fetch_fn(" ".join(keywords[:k]))
        if results:
            return results, k
    return [], 1
