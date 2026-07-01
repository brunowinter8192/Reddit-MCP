#!/usr/bin/env python3
# INFRASTRUCTURE
import json
import sys

import requests

DEFAULT_QUERY = "context window claude code"
HEADERS = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
SEARCH_URL = "https://www.reddit.com/search.json"
MIN_SELFTEXT = 500
TRUNCATION_LIMIT = 300


# ORCHESTRATOR

# Fetch posts, select first with substantial selftext, print full diagnostic
def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_QUERY
    post = select_post(query)
    print_diagnostic(post, query)


# FUNCTIONS

# Fetch posts for query at given limit; return list of post-data dicts
def fetch_posts(query: str, limit: int) -> list[dict]:
    params = {"q": query, "sort": "relevance", "limit": limit, "raw_json": 1}
    response = requests.get(SEARCH_URL, headers=HEADERS, params=params, timeout=10)
    response.raise_for_status()
    children = response.json()["data"]["children"]
    return [child["data"] for child in children]


# Select first post with selftext >= MIN_SELFTEXT chars; fall back to longest
def select_post(query: str) -> dict:
    posts = fetch_posts(query, 5)
    for post in posts:
        if len(post.get("selftext", "").strip()) >= MIN_SELFTEXT:
            return post
    # No match in first 5 — retry with limit=25
    posts = fetch_posts(query, 25)
    substantial = [p for p in posts if len(p.get("selftext", "").strip()) >= MIN_SELFTEXT]
    if substantial:
        return substantial[0]
    # Still no match — return longest selftext
    print("[NOTE: no post with ≥500-char selftext found; showing longest available]")
    return max(posts, key=lambda p: len(p.get("selftext", "")))


# Print full diagnostic for the selected post
def print_diagnostic(post: dict, query: str) -> None:
    selftext = post.get("selftext", "")
    title = post.get("title", "")

    print("=== POST SELECTION ===")
    print(f"Query: {query}")
    print(f"Post ID: {post.get('id')}")
    print(f"Title: {title}")
    print(f"Subreddit: r/{post.get('subreddit')}")
    print(f"Score: {post.get('score')} | Comments: {post.get('num_comments')}")
    print(f"Selected because: selftext length = {len(selftext)} chars")

    print("\n=== ALL TOP-LEVEL FIELDS FROM API RESPONSE ===")
    for key, value in sorted(post.items()):
        if isinstance(value, str) and len(value) > 100:
            print(f"  {key}: {value[:100]!r}... [{len(value)} chars]")
        else:
            print(f"  {key}: {value!r}")

    print("\n=== SELFTEXT — FULL CONTENT (no truncation) ===")
    print(selftext)

    full_json_size = len(json.dumps(post))
    print("\n=== SIZE BREAKDOWN ===")
    print(f"Selftext length: {len(selftext)} chars")
    print(f"Title length: {len(title)} chars")
    print(f"Full post-dict JSON size: {full_json_size} chars")
    print(f"Number of top-level fields available: {len(post)}")

    print("\n=== WHAT OUR src/reddit/* WOULD TRUNCATE TO ===")
    print(f"Title: {title}")
    print(f"Subreddit: r/{post.get('subreddit')}")
    print(f"Author: u/{post.get('author')}")
    print(f"Score: {post.get('score')} | Comments: {post.get('num_comments')}")
    truncated = selftext[:TRUNCATION_LIMIT]
    if len(selftext) > TRUNCATION_LIMIT:
        print(f"Text: {truncated}...")
        print(f"[NOTE: {len(selftext) - TRUNCATION_LIMIT} chars of selftext content NOT shown by current CLI formatter]")
    else:
        print(f"Text: {truncated}")
        print("[NOTE: selftext fits within 300-char limit — no truncation by CLI formatter]")


if __name__ == "__main__":
    main()
