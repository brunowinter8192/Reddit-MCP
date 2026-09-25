# INFRASTRUCTURE
import logging
import requests

from src.reddit.client import OAUTH_BASE, MAX_LIMIT, get_read_headers, keyword_fallback

MIN_LIMIT     = 5
EMPTY_QUERY   = "Empty query — provide 1-3 keywords."


# ORCHESTRATOR
def search_subreddits_workflow(query: str, sort_by: str = "relevance", limit: int = 25) -> str:
    log_start(query, sort_by, limit)
    capped_limit = cap_limit(limit)
    children, kw_level = keyword_fallback(query, make_fetcher(sort_by, capped_limit))
    if kw_level == 0:
        return EMPTY_QUERY
    if not children:
        return no_subreddits_message(query)
    log_found(kw_level, children)
    return format_subreddits(children)


# FUNCTIONS

def log_start(query: str, sort_by: str, limit: int) -> None:
    logging.info(f"search_subreddits: query={query}, sort_by={sort_by}, limit={limit}")


def cap_limit(limit: int) -> int:
    return min(max(limit, MIN_LIMIT), MAX_LIMIT)


def make_fetcher(sort_by: str, limit: int):
    def fetch(kw_query: str) -> list:
        return fetch_subreddit_search(kw_query, sort_by, limit)["data"]["children"]
    return fetch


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


def no_subreddits_message(query: str) -> str:
    keywords = query.split()[:3]
    return f"No subreddits found for '{keywords[0]}'."


def log_found(kw_level: int, children: list) -> None:
    logging.info(f"search_subreddits: keyword_level={kw_level}, found={len(children)}")


def format_subreddits(children: list) -> str:
    lines = []
    for item in children:
        s = item["data"]
        lines.append(f"r/{s['display_name']} ({count_subscribers(s):,})")
    return "\n".join(lines)


def count_subscribers(sub: dict) -> int:
    if sub["subscribers"] is None:
        logging.info(f"search_subreddits: r/{sub['display_name']} subscribers null, rendering 0")
        return 0
    return sub["subscribers"]
