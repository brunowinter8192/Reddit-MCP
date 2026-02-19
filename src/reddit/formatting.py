# INFRASTRUCTURE
import time


# FUNCTIONS

# Convert Unix timestamp to relative time string
def time_ago(created_utc: float) -> str:
    diff = int(time.time() - created_utc)
    if diff < 3600:
        return f"{diff // 60}m ago"
    if diff < 86400:
        return f"{diff // 3600}h ago"
    if diff < 2592000:
        return f"{diff // 86400}d ago"
    if diff < 31536000:
        return f"{diff // 2592000}mo ago"
    return f"{diff // 31536000}y ago"


# Deduplicate crossposted results, keep highest-scoring post per group
def dedup_posts(posts: list) -> list:
    groups = {}
    for post in posts:
        p = post.get("data", {})
        key = (p.get("title", "").lower().strip(), p.get("author", "").lower())
        if key not in groups:
            groups[key] = {"primary": post, "also_in": []}
        elif p.get("score", 0) > groups[key]["primary"].get("data", {}).get("score", 0):
            groups[key]["also_in"].append(groups[key]["primary"].get("data", {}).get("subreddit", ""))
            groups[key]["primary"] = post
        else:
            groups[key]["also_in"].append(p.get("subreddit", ""))
    return list(groups.values())


# Transform raw API response into clean post list
def format_posts(raw_data: dict) -> str:
    posts = raw_data.get("data", {}).get("children", [])

    if not posts:
        return "No posts found."

    deduped = dedup_posts(posts)
    dupes_removed = len(posts) - len(deduped)

    header = f"Found {len(deduped)} posts"
    if dupes_removed:
        header += f" ({dupes_removed} duplicates removed)"
    lines = [header + ":\n"]

    for group in deduped:
        p = group["primary"].get("data", {})
        also_in = group["also_in"]

        lines.append(f"---")
        lines.append(f"Title: {p.get('title', 'N/A')}")
        subreddit_line = f"Subreddit: r/{p.get('subreddit', 'N/A')}"
        if also_in:
            subreddit_line += f" (also in: {', '.join(f'r/{s}' for s in also_in)})"
        lines.append(subreddit_line)
        lines.append(f"Author: u/{p.get('author', 'N/A')}")
        lines.append(f"Score: {p.get('score', 0)} | Comments: {p.get('num_comments', 0)} | {time_ago(p.get('created_utc', 0))}")
        lines.append(f"ID: {p.get('id', 'N/A')}")
        lines.append(f"URL: {p.get('url', 'N/A')}")
        lines.append(f"Permalink: https://reddit.com{p.get('permalink', '')}")

        selftext = p.get("selftext", "")
        if selftext:
            preview = selftext[:300] + "..." if len(selftext) > 300 else selftext
            lines.append(f"Text: {preview}")
        lines.append("")

    return "\n".join(lines)
