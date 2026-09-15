# INFRASTRUCTURE
import re
from pathlib import Path

MD_DIR = Path(__file__).parent / "md"

NO_BODY_MARKER = "(no body — link/image post)"

# Labels from process-docs/discovery/eyeball_classification_report.md (U=USEFUL, P=PARTIAL, G=GARBAGE; ⭐=gold-post)
GROUND_TRUTH = {
    1: {
        "ClaudeAI":   ["U★", "U",  "U",  "U",  "U"],
        "ClaudeCode": ["P",       "U",  "U",  "U",  "U"],
        "Anthropic":  ["U",       "G",  "P",  "P",  "P"],
        "claude":     ["G",       "P",  "G",  "G",  "P"],
    },
    2: {
        "ClaudeAI":   ["P",       "U",  "G",  "P",  "U"],
        "ClaudeCode": ["U",       "G",  "P",  "G",  "P"],
        "Anthropic":  ["G",       "G",  "P",  "P",  "G"],
        "claude":     ["U",       "U★", "G", "U", "P"],
    },
    3: {
        "ClaudeAI":   ["P",       "G",  "P",  "G",  "U"],
        "ClaudeCode": ["U★", "G",  "G",  "G",  "G"],
        "Anthropic":  ["U",       "G",  "G",  "G",  "G"],
        "claude":     ["G",       "G",  "G",  "P",  "G"],
    },
    4: {
        "ClaudeAI":   ["U",       "G",  "U",  "P",  "P"],
        "ClaudeCode": ["U★", "U",  "P",  "U",  "G"],
        "Anthropic":  ["G",       "P",  "G",  "G",  "G"],
        "claude":     ["P",       "G",  "G",  "G",  "G"],
    },
    5: {
        "ClaudeAI":   ["U",       "U",  "G",  "P",  "G"],
        "ClaudeCode": ["U★", "U",  "U",  "U",  "P"],
        "Anthropic":  ["G",       "U",  "G",  "P",  "G"],
        "claude":     ["U",       "P",  "G",  "G",  "P"],
    },
    6: {
        "ClaudeAI":   ["U★", "P",  "P",  "U",  "P"],
        "ClaudeCode": ["P",       "P",  "G",  "P",  "G"],
        "Anthropic":  ["G",       "G",  "G",  "P",  "P"],
        "claude":     ["G",       "P",  "G",  "G",  "G"],
    },
    7: {
        "ClaudeAI":   ["U★", "U",  "U",  "U",  "P"],
        "ClaudeCode": ["U",       "P",  "P",  "U",  "G"],
        "Anthropic":  ["G",       "G",  "G",  "G",  "G"],
        "claude":     ["U",       "P",  "G",  "G",  "G"],
    },
    8: {
        "ClaudeAI":   ["U★", "U",  "P",  "U",  "G"],
        "ClaudeCode": ["P",       "G",  "G",  "U",  "G"],
        "Anthropic":  ["U",       "U",  "U",  "U",  "G"],
        "claude":     ["U",       "U",  "U",  "G",  "G"],
    },
    9: {
        "ClaudeAI":   ["G",       "P",  "G",  "G",  "G"],
        "ClaudeCode": ["P",       "G",  "G",  "G",  "G"],
        "Anthropic":  ["G",       "G",  "G",  "G",  "G"],
        "claude":     ["G",       "U",  "G",  "P",  "P"],
    },
    10: {
        "ClaudeAI":   ["U★", "G",  "G",  "P",  "G"],
        "ClaudeCode": ["G",       "P",  "G",  "P",  "U"],
        "Anthropic":  ["U",       "G",  "G",  "G",  "G"],
        "claude":     ["P",       "G",  "G",  "G",  "G"],
    },
}

# Meta-line parse patterns (middle dot U+00B7 used as field separator in MD output)
_DOT        = '·'
META_RE     = re.compile(
    r'score=(-?\d+)\s*' + _DOT + r'\s*comments=(\d+)\s*' + _DOT
    + r'\s*upvote_ratio=([\d.]+|—)\s*' + _DOT + r'\s*age=(\d+)d'
)
PERMALINK_RE = re.compile(r'\[permalink\]\(([^)]+)\)')
POST_ID_RE   = re.compile(r'/comments/([^/]+)/')


# FUNCTIONS

# Read all 10 tupel MDs; return list of 200 post dicts with gt_label attached
def parse_all_mds() -> list[dict]:
    posts = []
    for path in sorted(MD_DIR.glob("08_tupel_*.md")):
        posts.extend(parse_md_file(path))
    return posts


# Parse one tupel MD into per-post dicts; splits by sub-section then by rank block
def parse_md_file(path: Path) -> list[dict]:
    text     = path.read_text()
    hdr      = re.search(r'Tupel (\d+): "([^"]+)"', text)
    tupel_id = int(hdr.group(1))
    query    = hdr.group(2)

    posts = []
    for section in text.split('\n## r/')[1:]:
        sub = re.match(r'(\w+)', section).group(1)
        for block in section.split('\n### Rank ')[1:]:
            lines     = block.split('\n')
            rank_line = lines[0]
            rank      = int(re.match(r'(\d+)', rank_line).group(1))
            is_gold   = '⭐ GOLD-POST' in rank_line

            meta  = parse_meta(lines[1] if len(lines) > 1 else '')
            title = extract_title(lines[3] if len(lines) > 3 else '')

            body_lines = list(lines[5:]) if len(lines) > 5 else []
            while body_lines and body_lines[-1].strip() in ('', '---'):
                body_lines.pop()
            body = '\n'.join(body_lines)

            gt_raw   = GROUND_TRUTH[tupel_id][sub][rank - 1]
            gt_label = gt_raw.replace('★', '').replace('⭐', '').strip()

            posts.append({
                'tupel_id':           tupel_id,
                'query':              query,
                'sub':                sub,
                'rank':               rank,
                'score':              meta['score'],
                'num_comments':       meta['num_comments'],
                'upvote_ratio':       meta['upvote_ratio'],
                'age_days':           meta['age_days'],
                'title':              title,
                'body':               body,
                'is_gold':            is_gold,
                'post_id':            meta['post_id'],
                'permalink':          meta['permalink'],
                'has_no_body_marker': NO_BODY_MARKER in body,
                'gt_label':           gt_label,
                'filter':             None,
            })
    return posts


# Extract score/comments/upvote_ratio/age_days/permalink/post_id from one meta line
def parse_meta(line: str) -> dict:
    m            = META_RE.search(line)
    score        = int(m.group(1)) if m else 0
    num_comments = int(m.group(2)) if m else 0
    upvote_ratio = (float(m.group(3)) if m and m.group(3) != '—' else None)
    age_days     = int(m.group(4)) if m else 0
    perm_m       = PERMALINK_RE.search(line)
    permalink    = perm_m.group(1) if perm_m else ''
    pid_m        = POST_ID_RE.search(permalink)
    post_id      = pid_m.group(1) if pid_m else ''
    return {
        'score':        score,
        'num_comments': num_comments,
        'upvote_ratio': upvote_ratio,
        'age_days':     age_days,
        'permalink':    permalink,
        'post_id':      post_id,
    }


# Strip outer ** bold markers from title line produced by write_tuple_report
def extract_title(line: str) -> str:
    s = line.strip()
    if s.startswith('**') and s.endswith('**') and len(s) >= 4:
        return s[2:-2]
    return s
