# FUNCTIONS

# Transform raw API response into clean post list
def format_posts(raw_data: dict) -> str:
    posts = raw_data.get("data", {}).get("children", [])

    if not posts:
        return "No posts found."

    lines = [f"Found {len(posts)} posts:\n"]

    for post in posts:
        p = post.get("data", {})
        lines.append(f"---")
        lines.append(f"Title: {p.get('title', 'N/A')}")
        lines.append(f"Subreddit: r/{p.get('subreddit', 'N/A')}")
        lines.append(f"Author: u/{p.get('author', 'N/A')}")
        lines.append(f"Score: {p.get('score', 0)} | Comments: {p.get('num_comments', 0)}")
        lines.append(f"ID: {p.get('id', 'N/A')}")
        lines.append(f"URL: {p.get('url', 'N/A')}")
        lines.append(f"Permalink: https://reddit.com{p.get('permalink', '')}")

        selftext = p.get("selftext", "")
        if selftext:
            preview = selftext[:300] + "..." if len(selftext) > 300 else selftext
            lines.append(f"Text: {preview}")
        lines.append("")

    return "\n".join(lines)
