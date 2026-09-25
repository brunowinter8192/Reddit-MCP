# INFRASTRUCTURE
import logging
import time

import requests

from src.reddit.client import OAUTH_BASE, keyword_fallback

from src.reddit.render_posts import render_comments_md

LIMIT = 5


# FUNCTIONS

def fetch_all_subs(query: str, subreddits: list[str], headers: dict, limit: int = LIMIT, sort_by: str = "relevance") -> list[dict]:
    seen: dict[str, dict] = {}
    for sub in subreddits:
        def _fetch(kw_query: str, _sub=sub, _sort_by=sort_by) -> list:
            return fetch_sub_posts(_sub, kw_query, headers, limit, _sort_by)
        raw, kw_level = keyword_fallback(query, _fetch)
        for post in raw:
            pid = post["id"]
            if pid not in seen:
                selftext = post["selftext"]
                if selftext in ("[removed]", "[deleted]"):
                    selftext = ""
                post["selftext"] = selftext
                seen[pid] = post
        logging.info(f"index_subreddits: r/{sub}: keyword_level={kw_level}, posts_found={len(raw)}, unique_so_far={len(seen)}")
        time.sleep(1)
    return list(seen.values())


def fetch_sub_posts(sub: str, query: str, headers: dict, limit: int = LIMIT, sort_by: str = "relevance") -> list[dict]:
    url    = f"{OAUTH_BASE}/r/{sub}/search"
    params = {"q": query, "sort": sort_by, "t": "all",
              "limit": limit, "restrict_sr": "true", "type": "link", "raw_json": 1}
    resp = requests.get(url, headers=headers, params=params, timeout=15)
    resp.raise_for_status()
    return [child["data"] for child in resp.json()["data"]["children"]]


def fetch_all_comments(posts: list[dict], headers: dict) -> list[dict]:
    result = []
    for i, post in enumerate(posts):
        sub     = post["subreddit"]
        post_id = post["id"]
        comments_md = fetch_post_comments_md(sub, post_id, headers)
        result.append({**post, "_comments_md": comments_md})
        if i < len(posts) - 1:
            time.sleep(1)
    return result


def fetch_post_comments_md(sub: str, post_id: str, headers: dict) -> str:
    url    = f"{OAUTH_BASE}/r/{sub}/comments/{post_id}"
    params = {"sort": "top", "limit": 1000, "raw_json": 1}
    resp = requests.get(url, headers=headers, params=params, timeout=30)
    resp.raise_for_status()
    comments = collect_comments(resp.json())
    logging.info(f"index_subreddits: r/{sub}/{post_id}: comments_fetched={len(comments)}, top10={min(10, len(comments))}")
    return render_comments_md(comments)


def collect_comments(raw_data: list) -> list[dict]:
    children = raw_data[1]["data"]["children"]
    return walk_comments(children)


def walk_comments(children: list) -> list[dict]:
    result = []
    for item in children:
        if item.get("kind") != "t1":
            continue
        data = item["data"]
        result.append({
            "id":           data["id"],
            "parent_id":    data["parent_id"],
            "depth":        data["depth"],
            "score":        data["score"],
            "author":       data["author"],
            "body":         data["body"],
            "created_utc":  data["created_utc"],
        })
        replies = data.get("replies")
        if replies and isinstance(replies, dict):
            result.extend(walk_comments(replies["data"]["children"]))
    return result
