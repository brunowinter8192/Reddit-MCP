# INFRASTRUCTURE
import re

# [anchor](url) where url is a reddit user/u profile — anchor is a username, zero content
_USER_LINK = re.compile(
    r'\[([^\]]*)\]\(https?://(?:www\.)?reddit\.com/(?:user|u)/[^)]+\)'
)

# [anchor](url) where url is a reddit comment permalink (path contains /comment/)
_COMMENT_PERMALINK = re.compile(
    r'\[([^\]]*)\]\(https?://(?:www\.)?reddit\.com/r/[^)]+?/comment/[^)]*\)'
)

# Chrome token anchors: relative timestamps and UI labels
_CHROME_ANCHOR = re.compile(
    r'^(?:just now|\d+\s*(?:s|m|h|d|w|mo|y)\s*ago|edited|reply|permalink)\s*$',
    re.IGNORECASE,
)


# FUNCTIONS

# Collapse comment permalink with content anchor to anchor text only
def _collapse_comment_link(m: re.Match) -> str:
    anchor = m.group(1)
    if _CHROME_ANCHOR.match(anchor.strip()):
        return ""
    return anchor


# Strip reddit UI chrome links from markdown text
def strip_reddit_chrome_links(text: str) -> str:
    text = _USER_LINK.sub("", text)
    text = _COMMENT_PERMALINK.sub(_collapse_comment_link, text)
    return text
