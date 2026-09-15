# INFRASTRUCTURE
import re

# Tier-3 compiled patterns
RE_F3A   = re.compile(r'^Introducing\b', re.IGNORECASE)
RE_F3B_1 = re.compile(
    r'\bv?\d+\.\d+(?:\.\d+)?\s+(?:released|dropped|launched|just|out)\b', re.IGNORECASE
)
RE_F3B_2 = re.compile(
    r'\b(?:just\s+)?(?:released|dropped|launched)\s*[:.\-]?\s*\b(?:v?\d+|claude|opus|sonnet|haiku|gpt|gemini)',
    re.IGNORECASE,
)
RE_F3C = re.compile(
    r'\b(?:nerfed|cooked|scam|gaslighting|mythos|cripple[ds]?|silently\s+\w+|killed|destroyed|dogshit|broken)\b',
    re.IGNORECASE,
)
RE_F3D = re.compile(
    r'^(?:Anyone\s+else|Is\s+this\s+normal|Why\s+does|Why\s+is|How\s+is\s+this|Has\s+this\s+happened|Does\s+anyone)\b',
    re.IGNORECASE,
)


# FUNCTIONS

# Apply full filter pipeline (F1A-F3D per-post, then F4A per-tupel); mutates post['filter']
def apply_filter_pipeline(posts: list[dict]) -> list[dict]:
    for post in posts:
        post['filter'] = apply_tiers_1_to_3(post)

    tupel_map: dict[int, list[dict]] = {}
    for post in posts:
        tupel_map.setdefault(post['tupel_id'], []).append(post)

    for tupel_posts in tupel_map.values():
        hash_groups: dict[int, list[dict]] = {}
        for post in tupel_posts:
            h = hash(post['title'].lower().strip())
            hash_groups.setdefault(h, []).append(post)
        for group in hash_groups.values():
            if len(group) < 2:
                continue
            keeper = max(group, key=lambda p: p['score'])
            for post in group:
                if post is not keeper and post['filter'] is None:
                    post['filter'] = 'F4A'

    return posts


# Apply tier 1-3 filters in order; return first-firing filter name or None
def apply_tiers_1_to_3(post: dict) -> str | None:
    if post['has_no_body_marker']:
        return 'F1A'
    if post['upvote_ratio'] is not None and post['upvote_ratio'] < 0.70:
        return 'F2A'
    if post['score'] < 5 and post['num_comments'] < 5:
        return 'F2B'
    t = post['title']
    if RE_F3A.search(t):
        return 'F3A'
    if RE_F3B_1.search(t) or RE_F3B_2.search(t):
        return 'F3B'
    if RE_F3C.search(t):
        return 'F3C'
    if RE_F3D.match(t) and len(post['body']) < 200:
        return 'F3D'
    return None
