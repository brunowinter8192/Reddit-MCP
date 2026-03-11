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


# Transform raw API response into clean comment list
def format_comments(raw_data: dict) -> str:
    comments = raw_data.get("data", {}).get("children", [])

    if not comments:
        return "No comments found."

    lines = [f"Found {len(comments)} comments:\n"]

    for item in comments:
        c = item.get("data", {})
        body = c.get("body", "")
        preview = body[:300] + "..." if len(body) > 300 else body

        lines.append("---")
        lines.append(f"Subreddit: r/{c.get('subreddit', 'N/A')}")
        lines.append(f"Post: {c.get('link_title', 'N/A')}")
        lines.append(f"Score: {c.get('score', 0)} | {time_ago(c.get('created_utc', 0))}")
        lines.append(f"ID: {c.get('id', 'N/A')}")
        lines.append(f"Permalink: https://reddit.com{c.get('permalink', '')}")
        lines.append(f"Text: {preview}")
        lines.append("")

    return "\n".join(lines)


# Transform raw inbox/messages API response into clean message list
def format_messages(raw_data: dict) -> str:
    messages = raw_data.get("data", {}).get("children", [])

    if not messages:
        return "No messages found."

    lines = [f"Found {len(messages)} messages:\n"]

    for item in messages:
        m = item.get("data", {})
        body = m.get("body", "")
        preview = body[:300] + "..." if len(body) > 300 else body
        unread = "UNREAD" if m.get("new") else "read"
        msg_type = item.get("kind", "unknown")

        lines.append("---")
        lines.append(f"[{unread}] [{msg_type}]")
        lines.append(f"From: u/{m.get('author', 'N/A')} | To: u/{m.get('dest', 'N/A')}")
        if m.get("subreddit"):
            lines.append(f"Subreddit: r/{m.get('subreddit')}")
        lines.append(f"Subject: {m.get('subject', 'N/A')}")
        lines.append(f"Score: {m.get('score', 0)} | {time_ago(m.get('created_utc', 0))}")
        if m.get("context"):
            lines.append(f"Context: https://reddit.com{m.get('context')}")
        lines.append(f"Text: {preview}")
        lines.append("")

    return "\n".join(lines)
