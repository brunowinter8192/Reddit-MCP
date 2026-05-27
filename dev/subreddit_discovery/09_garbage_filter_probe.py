#!/usr/bin/env python3
# INFRASTRUCTURE

import re
from pathlib import Path

MD_DIR      = Path(__file__).parent / "08_layer4_top5_per_sub_reports"
REPORT_DIR  = Path(__file__).parent / "09_garbage_filter_probe_reports"
REPORT_PATH = REPORT_DIR / "2026-05-27_initial.md"

NO_BODY_MARKER = "(no body \u2014 link/image post)"

TUPEL_QUERIES = {
    1:  "claude code workflow tips",
    2:  "best claude code skills",
    3:  "claude code LSP",
    4:  "claude code token usage audit",
    5:  "claude code cache bug",
    6:  "claude code extra usage billing",
    7:  "claude code cheap model delegate",
    8:  "claude code reverse engineering",
    9:  "claude code legacy code reverse",
    10: "claude code design judgment",
}

# Labels from eyeball_classification_report.md (U=USEFUL, P=PARTIAL, G=GARBAGE; ⭐=gold-post)
GROUND_TRUTH = {
    1: {
        "ClaudeAI":   ["U\u2605", "U",  "U",  "U",  "U"],
        "ClaudeCode": ["P",       "U",  "U",  "U",  "U"],
        "Anthropic":  ["U",       "G",  "P",  "P",  "P"],
        "claude":     ["G",       "P",  "G",  "G",  "P"],
    },
    2: {
        "ClaudeAI":   ["P",       "U",  "G",  "P",  "U"],
        "ClaudeCode": ["U",       "G",  "P",  "G",  "P"],
        "Anthropic":  ["G",       "G",  "P",  "P",  "G"],
        "claude":     ["U",       "U\u2605", "G", "U", "P"],
    },
    3: {
        "ClaudeAI":   ["P",       "G",  "P",  "G",  "U"],
        "ClaudeCode": ["U\u2605", "G",  "G",  "G",  "G"],
        "Anthropic":  ["U",       "G",  "G",  "G",  "G"],
        "claude":     ["G",       "G",  "G",  "P",  "G"],
    },
    4: {
        "ClaudeAI":   ["U",       "G",  "U",  "P",  "P"],
        "ClaudeCode": ["U\u2605", "U",  "P",  "U",  "G"],
        "Anthropic":  ["G",       "P",  "G",  "G",  "G"],
        "claude":     ["P",       "G",  "G",  "G",  "G"],
    },
    5: {
        "ClaudeAI":   ["U",       "U",  "G",  "P",  "G"],
        "ClaudeCode": ["U\u2605", "U",  "U",  "U",  "P"],
        "Anthropic":  ["G",       "U",  "G",  "P",  "G"],
        "claude":     ["U",       "P",  "G",  "G",  "P"],
    },
    6: {
        "ClaudeAI":   ["U\u2605", "P",  "P",  "U",  "P"],
        "ClaudeCode": ["P",       "P",  "G",  "P",  "G"],
        "Anthropic":  ["G",       "G",  "G",  "P",  "P"],
        "claude":     ["G",       "P",  "G",  "G",  "G"],
    },
    7: {
        "ClaudeAI":   ["U\u2605", "U",  "U",  "U",  "P"],
        "ClaudeCode": ["U",       "P",  "P",  "U",  "G"],
        "Anthropic":  ["G",       "G",  "G",  "G",  "G"],
        "claude":     ["U",       "P",  "G",  "G",  "G"],
    },
    8: {
        "ClaudeAI":   ["U\u2605", "U",  "P",  "U",  "G"],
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
        "ClaudeAI":   ["U\u2605", "G",  "G",  "P",  "G"],
        "ClaudeCode": ["G",       "P",  "G",  "P",  "U"],
        "Anthropic":  ["U",       "G",  "G",  "G",  "G"],
        "claude":     ["P",       "G",  "G",  "G",  "G"],
    },
}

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

# Meta-line parse patterns (middle dot U+00B7 used as field separator in MD output)
_DOT        = '\u00b7'
META_RE     = re.compile(
    r'score=(-?\d+)\s*' + _DOT + r'\s*comments=(\d+)\s*' + _DOT
    + r'\s*upvote_ratio=([\d.]+|\u2014)\s*' + _DOT + r'\s*age=(\d+)d'
)
PERMALINK_RE = re.compile(r'\[permalink\]\(([^)]+)\)')
POST_ID_RE   = re.compile(r'/comments/([^/]+)/')

ALL_FILTERS  = ['F1A', 'F2A', 'F2B', 'F3A', 'F3B', 'F3C', 'F3D', 'F4A']
TIER_FILTERS = {
    'Tier 1': ['F1A'],
    'Tier 2': ['F2A', 'F2B'],
    'Tier 3': ['F3A', 'F3B', 'F3C', 'F3D'],
    'Tier 4': ['F4A'],
}


# ORCHESTRATOR

# Parse 200 posts from 10 MDs, apply filter pipeline, write report, print [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    posts = parse_all_mds()
    posts = apply_filter_pipeline(posts)
    REPORT_PATH.write_text(build_report(posts))

    dropped         = sum(1 for p in posts if p['filter'])
    garbage_dropped = sum(1 for p in posts if p['filter'] and p['gt_label'] == 'G')
    useful_survived = sum(1 for p in posts if not p['filter'] and p['gt_label'] == 'U')
    print(
        f"[DONE] posts=200 | dropped={dropped} | survived={200 - dropped} | "
        f"garbage_recall={garbage_dropped / 100:.0%} | "
        f"useful_recall={useful_survived / 57:.0%} | report={REPORT_PATH}"
    )


# FUNCTIONS

# Read all 10 tupel MDs; return list of 200 post dicts with gt_label attached
def parse_all_mds() -> list[dict]:
    posts = []
    for path in sorted(MD_DIR.glob("tupel_*.md")):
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
            is_gold   = '\u2b50 GOLD-POST' in rank_line

            meta  = parse_meta(lines[1] if len(lines) > 1 else '')
            title = extract_title(lines[3] if len(lines) > 3 else '')

            body_lines = list(lines[5:]) if len(lines) > 5 else []
            while body_lines and body_lines[-1].strip() in ('', '---'):
                body_lines.pop()
            body = '\n'.join(body_lines)

            gt_raw   = GROUND_TRUTH[tupel_id][sub][rank - 1]
            gt_label = gt_raw.replace('\u2605', '').replace('\u2b50', '').strip()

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
    upvote_ratio = (float(m.group(3)) if m and m.group(3) != '\u2014' else None)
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


# Build complete MD report string from annotated posts list
def build_report(posts: list[dict]) -> str:
    L: list[str] = []

    # §1 Pipeline Spec
    L += [
        "# Probe 9 \u2014 Structural Garbage Filter Pipeline",
        "",
        "Generated: 2026-05-27 | Input: 200 posts (10 tupels \xd7 4 subs \xd7 5 ranks)",
        "",
        "## 1. Pipeline Spec",
        "",
        "Filters apply in fixed order; first-fires rule: each post is labeled by the first matching filter.",
        "",
        "**Tier 1 \u2014 Deterministic Drops**",
        "",
        "- **F1A** `has_no_body_marker`: body contains exact line `(no body \u2014 link/image post)` \u2192 drop",
        "",
        "**Tier 2 \u2014 Threshold Filters**",
        "",
        "- **F2A** `upvote_ratio < 0.70` \u2192 drop",
        "- **F2B** `score < 5 AND num_comments < 5` \u2192 drop",
        "",
        "**Tier 3 \u2014 Title Pattern Filters**",
        "",
        "- **F3A** title `^Introducing\\b` (case-insensitive) \u2192 drop",
        "- **F3B** title matches version-release pattern (either):",
        r"  - `\bv?\d+\.\d+(?:\.\d+)?\s+(?:released|dropped|launched|just|out)\b`",
        r"  - `\b(?:just\s+)?(?:released|dropped|launched)\s*[:.\-]?\s*\b(?:v?\d+|claude|opus|sonnet|haiku|gpt|gemini)`",
        "- **F3C** title `\\b(?:nerfed|cooked|scam|gaslighting|mythos|cripple[ds]?|silently\\s+\\w+|killed|destroyed|dogshit|broken)\\b`",
        "- **F3D** title `^(?:Anyone\\s+else|Is\\s+this\\s+normal|Why\\s+does|Why\\s+is|How\\s+is\\s+this|Has\\s+this\\s+happened|Does\\s+anyone)\\b` AND `len(body) < 200` \u2192 drop",
        "",
        "**Tier 4 \u2014 Crosspost Dedup (within tupel)**",
        "",
        "- **F4A** group all 20 posts of a tupel by `hash(title.lower().strip())`; for any hash with multiple posts keep the highest-score one, drop the rest.",
        "",
    ]

    # Compute per-filter stats
    filter_posts: dict[str, list[dict]] = {f: [] for f in ALL_FILTERS}
    survived: list[dict] = []
    for post in posts:
        if post['filter']:
            filter_posts[post['filter']].append(post)
        else:
            survived.append(post)

    def _stats(group: list[dict]) -> tuple[int, int, int, str]:
        n   = len(group)
        tp  = sum(1 for p in group if p['gt_label'] == 'G')
        fp  = sum(1 for p in group if p['gt_label'] in ('U', 'P'))
        prc = f"{tp / n:.0%}" if n else "\u2014"
        return n, tp, fp, prc

    all_dropped                        = [p for p in posts if p['filter']]
    all_n, all_tp, all_fp, all_prc    = _stats(all_dropped)
    useful_surv  = sum(1 for p in survived if p['gt_label'] == 'U')
    partial_surv = sum(1 for p in survived if p['gt_label'] == 'P')
    garbage_surv = sum(1 for p in survived if p['gt_label'] == 'G')

    # §2 Aggregate Results
    L += ["## 2. Aggregate Results", ""]
    L += [
        "| Filter | Posts dropped | TP (correctly dropped GARBAGE) | FP (dropped USEFUL or PARTIAL) | Precision |",
        "|---|---|---|---|---|",
    ]
    for f in ALL_FILTERS:
        n, tp, fp, prc = _stats(filter_posts[f])
        L.append(f"| {f} | {n} | {tp} | {fp} | {prc} |")
    L += [f"| **(all)** | **{all_n}** | **{all_tp}** | **{all_fp}** | **{all_prc}** |", ""]

    L += ["**Per-Tier Rollup:**", "", "| Tier | Filters | Total dropped | TP | FP |", "|---|---|---|---|---|"]
    for tier, filters in TIER_FILTERS.items():
        tier_posts = [p for f in filters for p in filter_posts[f]]
        n, tp, fp, _ = _stats(tier_posts)
        L.append(f"| {tier} | {', '.join(filters)} | {n} | {tp} | {fp} |")
    L.append("")

    L += [
        "**Headline:**",
        "",
        "- Posts total: 200",
        "- Ground-truth: USEFUL=57 / PARTIAL=43 / GARBAGE=100",
        f"- Posts after full filter: {200 - all_n}",
        f"- Of surviving {200 - all_n}: USEFUL={useful_surv}, PARTIAL={partial_surv}, GARBAGE={garbage_surv}",
        f"- **Garbage Recall** (garbage caught / 100): {(100 - garbage_surv) / 100:.0%} ({100 - garbage_surv}/100)",
        f"- **Useful Recall** (useful survived / 57): {useful_surv / 57:.0%} ({useful_surv}/57)",
        "",
    ]

    # §3 Per-Tupel Results
    tupel_groups: dict[int, list[dict]] = {}
    for post in posts:
        tupel_groups.setdefault(post['tupel_id'], []).append(post)

    L += ["## 3. Per-Tupel Results", ""]
    L += [
        "| Tupel | Query | Posts before | Posts after | Survivors USEFUL | Survivors PARTIAL | Survivors GARBAGE | Garbage Removed |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for tid in sorted(tupel_groups):
        tp_posts  = tupel_groups[tid]
        surv      = [p for p in tp_posts if not p['filter']]
        total_g   = sum(1 for p in tp_posts if p['gt_label'] == 'G')
        sg        = sum(1 for p in surv if p['gt_label'] == 'G')
        su        = sum(1 for p in surv if p['gt_label'] == 'U')
        sp        = sum(1 for p in surv if p['gt_label'] == 'P')
        g_removed = total_g - sg
        L.append(
            f"| {tid} | {TUPEL_QUERIES[tid]} | {len(tp_posts)} | {len(surv)} "
            f"| {su} | {sp} | {sg} | {g_removed}/{total_g} |"
        )
    L.append("")

    for tid in sorted(tupel_groups):
        tp_posts = tupel_groups[tid]
        surv     = [p for p in tp_posts if not p['filter']]
        L += [f"### Tupel {tid} \u2014 \"{TUPEL_QUERIES[tid]}\"", ""]
        if not surv:
            L += ["*(no survivors)*", ""]
            continue
        L += ["| Rank | Sub | Title | Label |", "|---|---|---|---|"]
        for p in surv:
            t = p['title'][:80] + ('\u2026' if len(p['title']) > 80 else '')
            L.append(f"| {p['rank']} | r/{p['sub']} | {t} | {p['gt_label']} |")
        L.append("")

    # §4 False Positives Detail
    L += ["## 4. False Positives Detail", ""]
    fps = [p for p in posts if p['filter'] and p['gt_label'] in ('U', 'P')]
    if not fps:
        L += ["*(no false positives)*", ""]
    else:
        L += [
            f"Total false positives: **{len(fps)}** \u2014 posts dropped that were labeled USEFUL or PARTIAL.",
            "",
            "| Tupel | Sub | Rank | Filter | Label | Title |",
            "|---|---|---|---|---|---|",
        ]
        for p in sorted(fps, key=lambda x: (x['tupel_id'], x['sub'], x['rank'])):
            t = p['title'][:80] + ('\u2026' if len(p['title']) > 80 else '')
            L.append(f"| {p['tupel_id']} | r/{p['sub']} | {p['rank']} | {p['filter']} | {p['gt_label']} | {t} |")
        L.append("")

    # §5 False Negatives Summary
    L += [
        "## 5. False Negatives Summary",
        "",
        "Garbage-labeled posts that survived all filters (topic-dependent garbage \u2014 not catchable structurally).",
        "",
        "| Tupel | Query | Garbage survived | Garbage total |",
        "|---|---|---|---|",
    ]
    total_fn = 0
    for tid in sorted(tupel_groups):
        tp_posts = tupel_groups[tid]
        total_g  = sum(1 for p in tp_posts if p['gt_label'] == 'G')
        fn_g     = sum(1 for p in tp_posts if p['gt_label'] == 'G' and not p['filter'])
        total_fn += fn_g
        L.append(f"| {tid} | {TUPEL_QUERIES[tid]} | {fn_g} | {total_g} |")
    L += [f"| **Total** | | **{total_fn}** | **100** |", ""]

    return "\n".join(L)


if __name__ == "__main__":
    main()
