# INFRASTRUCTURE
# From text_cleaning.py: strip reddit UI chrome links from markdown
from src.reddit.text_cleaning import strip_reddit_chrome_links

# FUNCTIONS

# Detect noise comments — AutoModerator, deleted/removed, bot boilerplate
def _is_noise(c: dict) -> bool:
    if c["author"] == "AutoModerator":
        return True
    body = (c.get("body") or "").strip()
    if body in ("[deleted]", "[removed]"):
        return True
    body_lower = body.lower()
    if "i am a bot" in body_lower or "performed automatically" in body_lower:
        return True
    return False


# Render top-10-by-score comments as tree-grouped MD block (design-v3)
def render_comments_md(comments: list[dict]) -> str:
    if not comments:
        return ""

    comments = [c for c in comments if not _is_noise(c)]
    if not comments:
        return ""

    top10 = sorted(comments, key=lambda c: c["score"], reverse=True)[:10]
    top10_fullids = {f"t1_{c['id']}" for c in top10}

    depth0_picks = sorted(
        [c for c in top10 if c["depth"] == 0],
        key=lambda c: c["score"], reverse=True,
    )
    children_of: dict[str, list[dict]] = {}
    orphans: list[dict] = []
    for c in top10:
        if c["depth"] == 0:
            continue
        if c["parent_id"] in top10_fullids:
            children_of.setdefault(c["parent_id"], []).append(c)
        else:
            orphans.append(c)

    lines: list[str] = ["## Top Comments (10 score-sorted, tree-grouped)", ""]

    def render_node(c: dict, level: int) -> None:
        heading = "#" * (3 + min(level, 2))
        prefix  = ("↳↳ " if level >= 2 else "↳ " if level == 1 else "")
        lines.append(f"{heading} {prefix}u/{c['author']}")
        lines.append("")
        lines.append(strip_reddit_chrome_links(c["body"].strip()))
        lines.append("")
        fullid = f"t1_{c['id']}"
        for child in sorted(children_of.get(fullid, []), key=lambda x: x["score"], reverse=True):
            render_node(child, level + 1)

    for c in depth0_picks:
        render_node(c, 0)

    if orphans:
        lines += ["---", "", "## Standalone replies (parent not in top 10)", ""]
        for c in sorted(orphans, key=lambda x: x["score"], reverse=True):
            render_node(c, c["depth"])

    return "\n".join(lines)


# Render one post dict as Markdown — title + selftext + comments block (design-v3: no metadata)
def build_markdown(post: dict) -> str:
    lines = [f"# {post.get('title', '')}"]
    selftext = str(post.get("selftext", "")).strip()
    if selftext:
        lines += ["", "---", "", strip_reddit_chrome_links(selftext)]
    comments_md = post.get("_comments_md", "")
    if comments_md:
        lines += ["", "---", "", comments_md]
    return "\n".join(lines)
