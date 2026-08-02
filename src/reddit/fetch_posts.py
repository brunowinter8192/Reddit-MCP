# INFRASTRUCTURE
import logging
import time

import requests

# From client.py: OAuth base URL and keyword-fallback retry helper
from src.reddit.client import OAUTH_BASE, keyword_fallback

# From render_posts.py: render fetched comment tree as MD block
from src.reddit.render_posts import render_comments_md

LIMIT = 5


# FUNCTIONS

# Fetch top-N per sort_by from each sub with keyword fallback; 1s sleep between calls; return raw post list
def fetch_all_subs(query: str, subreddits: list[str], headers: dict, limit: int = LIMIT, sort_by: str = "relevance") -> list[dict]:
    seen: dict[str, dict] = {}
    for sub in subreddits:
        def _fetch(kw_query: str, _sub=sub, _sort_by=sort_by) -> list:
            return fetch_sub_posts(_sub, kw_query, headers, limit, _sort_by)
        raw, kw_level = keyword_fallback(query, _fetch)
        for post in raw:
            pid = post.get("id", "")
            if pid and pid not in seen:
                selftext = str(post.get("selftext") or "")
                if selftext in ("[removed]", "[deleted]"):
                    selftext = ""
                post["selftext"] = selftext
                seen[pid] = post
        logging.info(f"index_subreddits: r/{sub}: keyword_level={kw_level}, posts_found={len(raw)}, unique_so_far={len(seen)}")
        time.sleep(1)
    return list(seen.values())


# Fetch /r/<sub>/search sort=sort_by limit=N via OAuth; return raw child data list
def fetch_sub_posts(sub: str, query: str, headers: dict, limit: int = LIMIT, sort_by: str = "relevance") -> list[dict]:
    url    = f"{OAUTH_BASE}/r/{sub}/search"
    params = {"q": query, "sort": sort_by, "t": "all",
              "limit": limit, "restrict_sr": "true", "type": "link", "raw_json": 1}
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=15)
        resp.raise_for_status()
        return [child["data"] for child in resp.json()["data"]["children"]]
    except requests.exceptions.RequestException as exc:
        logging.warning(f"index_subreddits: r/{sub} fetch failed: {exc}")
        return []


# Fetch top comments for each post; attach _comments_md; 1s sleep between calls
def fetch_all_comments(posts: list[dict], headers: dict) -> list[dict]:
    result = []
    for i, post in enumerate(posts):
        sub     = post.get("subreddit", "")
        post_id = post.get("id", "")
        comments_md = fetch_post_comments_md(sub, post_id, headers)
        result.append({**post, "_comments_md": comments_md})
        if i < len(posts) - 1:
            time.sleep(1)
    return result


# Fetch comment tree for one post via OAuth; return rendered MD block or ""
def fetch_post_comments_md(sub: str, post_id: str, headers: dict) -> str:
    url    = f"{OAUTH_BASE}/r/{sub}/comments/{post_id}"
    params = {"sort": "top", "limit": 1000, "raw_json": 1}
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        resp.raise_for_status()
        comments = collect_comments(resp.json())
        logging.info(f"index_subreddits: r/{sub}/{post_id}: comments_fetched={len(comments)}, top10={min(10, len(comments))}")
        return render_comments_md(comments)
    except requests.exceptions.RequestException as exc:
        logging.warning(f"index_subreddits: r/{sub}/{post_id} comments failed: {exc}")
        return ""


# Extract flat comment list from raw two-element API response
def collect_comments(raw_data: list) -> list[dict]:
    children = raw_data[1].get("data", {}).get("children", [])
    return walk_comments(children)


# Recursively walk t1 children; skip more-stubs; return flat list with (id, parent_id, depth, score, author, body, created_utc)
def walk_comments(children: list) -> list[dict]:
    result = []
    for item in children:
        if item.get("kind") != "t1":
            continue
        data = item.get("data", {})
        result.append({
            "id":           data.get("id", ""),
            "parent_id":    data.get("parent_id", ""),
            "depth":        data.get("depth", 0),
            "score":        data.get("score", 0),
            "author":       data.get("author", "[deleted]"),
            "body":         data.get("body", ""),
            "created_utc":  data.get("created_utc"),
        })
        replies = data.get("replies")
        if replies and isinstance(replies, dict):
            result.extend(walk_comments(replies.get("data", {}).get("children", [])))
    return result
