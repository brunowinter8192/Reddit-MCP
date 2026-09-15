# INFRASTRUCTURE
import datetime

# From text_cleaning.py: strip reddit UI chrome links from markdown
from src.reddit.text_cleaning import strip_reddit_chrome_links

# FUNCTIONS

# Format a unix timestamp as ISO 8601 UTC date; missing/null/zero returns ""
def format_date(created_utc) -> str:
    if not created_utc:
        return ""
    return datetime.datetime.fromtimestamp(created_utc, tz=datetime.timezone.utc).strftime("%Y-%m-%d")


# Format a Reddit score as "N points"; only a genuinely absent (None) score returns "" — 0 is a real score, not missing
def format_score(score) -> str:
    if score is None:
        return ""
    return f"{score} points"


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


# Filter noise then select top-10-by-score from the remaining comment pool
def _select_top10(comments: list[dict]) -> list[dict]:
    filtered = [c for c in comments if not _is_noise(c)]
    if not filtered:
        return []
    return sorted(filtered, key=lambda c: c.get("score") or 0, reverse=True)[:10]


# Split top10 into depth-0 picks, parent->children map, and orphans (picked parent not in top10)
def _group_comments(top10: list[dict]) -> tuple[list[dict], dict[str, list[dict]], list[dict]]:
    top10_fullids = {f"t1_{c['id']}" for c in top10}

    depth0_picks = sorted(
        [c for c in top10 if c["depth"] == 0],
        key=lambda c: c.get("score") or 0, reverse=True,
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
    return depth0_picks, children_of, orphans


# Recursively append one comment + its picked children to lines (heading level + prefix by depth)
def _render_node(c: dict, level: int, children_of: dict[str, list[dict]], lines: list[str]) -> None:
    heading = "#" * (3 + min(level, 2))
    prefix  = ("↳↳ " if level >= 2 else "↳ " if level == 1 else "")
    date = format_date(c.get("created_utc"))
    score = format_score(c.get("score"))
    meta_bits = [b for b in (date, score) if b]
    meta_suffix = f" ({', '.join(meta_bits)})" if meta_bits else ""
    lines.append(f"{heading} {prefix}u/{c['author']}{meta_suffix}")
    lines.append("")
    lines.append(strip_reddit_chrome_links(c["body"].strip()))
    lines.append("")
    fullid = f"t1_{c['id']}"
    for child in sorted(children_of.get(fullid, []), key=lambda x: x.get("score") or 0, reverse=True):
        _render_node(child, level + 1, children_of, lines)


# Render top-10-by-score comments as tree-grouped MD block (design-v3)
def render_comments_md(comments: list[dict]) -> str:
    if not comments:
        return ""

    top10 = _select_top10(comments)
    if not top10:
        return ""

    depth0_picks, children_of, orphans = _group_comments(top10)

    lines: list[str] = ["## Top Comments (10 score-sorted, tree-grouped)", ""]

    for c in depth0_picks:
        _render_node(c, 0, children_of, lines)

    if orphans:
        lines += ["---", "", "## Standalone replies (parent not in top 10)", ""]
        for c in sorted(orphans, key=lambda x: x.get("score") or 0, reverse=True):
            _render_node(c, c["depth"], children_of, lines)

    return "\n".join(lines)


# Render one post dict as Markdown — title + date/score + selftext + comments block (design-v3: metadata-reduced except date/score)
def build_markdown(post: dict) -> str:
    lines = [f"# {post.get('title', '')}"]
    date = format_date(post.get("created_utc"))
    score = format_score(post.get("score"))
    meta_bits = [f"Posted: {date}" if date else "", score]
    meta_bits = [b for b in meta_bits if b]
    if meta_bits:
        lines += ["", " · ".join(meta_bits)]
    selftext = str(post.get("selftext", "")).strip()
    if selftext:
        lines += ["", "---", "", strip_reddit_chrome_links(selftext)]
    comments_md = post.get("_comments_md", "")
    if comments_md:
        lines += ["", "---", "", comments_md]
    return "\n".join(lines)
