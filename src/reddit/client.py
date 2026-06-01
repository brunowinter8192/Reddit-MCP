# INFRASTRUCTURE
from src.reddit.browser import get_browser_tab, ensure_logged_in

OAUTH_BASE = "https://oauth.reddit.com"
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
API_BASE = "https://www.reddit.com"
MAX_LIMIT = 100
COMMENTS_MAX_LIMIT = 500
INBOX_MAX_LIMIT = 100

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
