# INFRASTRUCTURE
import datetime

from src.reddit.text_cleaning import strip_reddit_chrome_links


# FUNCTIONS

def build_markdown(post: dict) -> str:
    lines = [f"# {post['title']}"]
    date = format_date(post["created_utc"])
    score = format_score(post["score"])
    lines += ["", f"Posted: {date} · {score}"]
    selftext = post["selftext"].strip()
    if selftext:
        lines += ["", "---", "", strip_reddit_chrome_links(selftext)]
    comments_md = post["_comments_md"]
    if comments_md:
        lines += ["", "---", "", comments_md]
    return "\n".join(lines)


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
        for c in sorted(orphans, key=lambda x: x["score"], reverse=True):
            _render_node(c, c["depth"], children_of, lines)

    return "\n".join(lines)


def _select_top10(comments: list[dict]) -> list[dict]:
    filtered = [c for c in comments if not _is_noise(c)]
    if not filtered:
        return []
    return sorted(filtered, key=lambda c: c["score"], reverse=True)[:10]


def _is_noise(c: dict) -> bool:
    if c["author"] == "AutoModerator":
        return True
    body = c["body"].strip()
    if body in ("[deleted]", "[removed]"):
        return True
    body_lower = body.lower()
    if "i am a bot" in body_lower or "performed automatically" in body_lower:
        return True
    return False


def _group_comments(top10: list[dict]) -> tuple[list[dict], dict[str, list[dict]], list[dict]]:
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
    return depth0_picks, children_of, orphans


def _render_node(c: dict, level: int, children_of: dict[str, list[dict]], lines: list[str]) -> None:
    heading = "#" * (3 + min(level, 2))
    prefix  = ("↳↳ " if level >= 2 else "↳ " if level == 1 else "")
    date = format_date(c["created_utc"])
    score = format_score(c["score"])
    lines.append(f"{heading} {prefix}u/{c['author']} ({date}, {score})")
    lines.append("")
    lines.append(strip_reddit_chrome_links(c["body"].strip()))
    lines.append("")
    fullid = f"t1_{c['id']}"
    for child in sorted(children_of.get(fullid, []), key=lambda x: x["score"], reverse=True):
        _render_node(child, level + 1, children_of, lines)


def format_date(created_utc) -> str:
    return datetime.datetime.fromtimestamp(created_utc, tz=datetime.timezone.utc).strftime("%Y-%m-%d")


def format_score(score) -> str:
    return f"{score} points"
