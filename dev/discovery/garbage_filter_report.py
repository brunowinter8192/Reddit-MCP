# INFRASTRUCTURE
from pathlib import Path

REPORT_DIR  = Path(__file__).parent / "md"
REPORT_PATH = REPORT_DIR / "09_2026-05-27_initial.md"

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

ALL_FILTERS  = ['F1A', 'F2A', 'F2B', 'F3A', 'F3B', 'F3C', 'F3D', 'F4A']
TIER_FILTERS = {
    'Tier 1': ['F1A'],
    'Tier 2': ['F2A', 'F2B'],
    'Tier 3': ['F3A', 'F3B', 'F3C', 'F3D'],
    'Tier 4': ['F4A'],
}


# FUNCTIONS
def build_pipeline_spec_lines() -> list[str]:
    # §1 Pipeline Spec
    return [
        "# Probe 9 — Structural Garbage Filter Pipeline",
        "",
        "Generated: 2026-05-27 | Input: 200 posts (10 tupels × 4 subs × 5 ranks)",
        "",
        "## 1. Pipeline Spec",
        "",
        "Filters apply in fixed order; first-fires rule: each post is labeled by the first matching filter.",
        "",
        "**Tier 1 — Deterministic Drops**",
        "",
        "- **F1A** `has_no_body_marker`: body contains exact line `(no body — link/image post)` → drop",
        "",
        "**Tier 2 — Threshold Filters**",
        "",
        "- **F2A** `upvote_ratio < 0.70` → drop",
        "- **F2B** `score < 5 AND num_comments < 5` → drop",
        "",
        "**Tier 3 — Title Pattern Filters**",
        "",
        "- **F3A** title `^Introducing\\b` (case-insensitive) → drop",
        "- **F3B** title matches version-release pattern (either):",
        r"  - `\bv?\d+\.\d+(?:\.\d+)?\s+(?:released|dropped|launched|just|out)\b`",
        r"  - `\b(?:just\s+)?(?:released|dropped|launched)\s*[:.\-]?\s*\b(?:v?\d+|claude|opus|sonnet|haiku|gpt|gemini)`",
        "- **F3C** title `\\b(?:nerfed|cooked|scam|gaslighting|mythos|cripple[ds]?|silently\\s+\\w+|killed|destroyed|dogshit|broken)\\b`",
        "- **F3D** title `^(?:Anyone\\s+else|Is\\s+this\\s+normal|Why\\s+does|Why\\s+is|How\\s+is\\s+this|Has\\s+this\\s+happened|Does\\s+anyone)\\b` AND `len(body) < 200` → drop",
        "",
        "**Tier 4 — Crosspost Dedup (within tupel)**",
        "",
        "- **F4A** group all 20 posts of a tupel by `hash(title.lower().strip())`; for any hash with multiple posts keep the highest-score one, drop the rest.",
        "",
    ]


def filter_stats(group: list[dict]) -> tuple[int, int, int, str]:
    n   = len(group)
    tp  = sum(1 for p in group if p['gt_label'] == 'G')
    fp  = sum(1 for p in group if p['gt_label'] in ('U', 'P'))
    prc = f"{tp / n:.0%}" if n else "—"
    return n, tp, fp, prc


def group_by_filter(posts: list[dict]) -> tuple[dict[str, list[dict]], list[dict]]:
    filter_posts: dict[str, list[dict]] = {f: [] for f in ALL_FILTERS}
    survived: list[dict] = []
    for post in posts:
        if post['filter']:
            filter_posts[post['filter']].append(post)
        else:
            survived.append(post)
    return filter_posts, survived


def group_by_tupel(posts: list[dict]) -> dict[int, list[dict]]:
    tupel_groups: dict[int, list[dict]] = {}
    for post in posts:
        tupel_groups.setdefault(post['tupel_id'], []).append(post)
    return tupel_groups


def build_aggregate_results_lines(posts: list[dict]) -> list[str]:
    # §2 Aggregate Results
    filter_posts, survived = group_by_filter(posts)

    all_dropped                     = [p for p in posts if p['filter']]
    all_n, all_tp, all_fp, all_prc  = filter_stats(all_dropped)
    useful_surv  = sum(1 for p in survived if p['gt_label'] == 'U')
    partial_surv = sum(1 for p in survived if p['gt_label'] == 'P')
    garbage_surv = sum(1 for p in survived if p['gt_label'] == 'G')

    L: list[str] = ["## 2. Aggregate Results", ""]
    L += [
        "| Filter | Posts dropped | TP (correctly dropped GARBAGE) | FP (dropped USEFUL or PARTIAL) | Precision |",
        "|---|---|---|---|---|",
    ]
    for f in ALL_FILTERS:
        n, tp, fp, prc = filter_stats(filter_posts[f])
        L.append(f"| {f} | {n} | {tp} | {fp} | {prc} |")
    L += [f"| **(all)** | **{all_n}** | **{all_tp}** | **{all_fp}** | **{all_prc}** |", ""]

    L += ["**Per-Tier Rollup:**", "", "| Tier | Filters | Total dropped | TP | FP |", "|---|---|---|---|---|"]
    for tier, filters in TIER_FILTERS.items():
        tier_posts = [p for f in filters for p in filter_posts[f]]
        n, tp, fp, _ = filter_stats(tier_posts)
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
    return L


def build_per_tupel_lines(posts: list[dict]) -> list[str]:
    # §3 Per-Tupel Results
    tupel_groups = group_by_tupel(posts)

    L: list[str] = ["## 3. Per-Tupel Results", ""]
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
        L += [f"### Tupel {tid} — \"{TUPEL_QUERIES[tid]}\"", ""]
        if not surv:
            L += ["*(no survivors)*", ""]
            continue
        L += ["| Rank | Sub | Title | Label |", "|---|---|---|---|"]
        for p in surv:
            t = p['title'][:80] + ('…' if len(p['title']) > 80 else '')
            L.append(f"| {p['rank']} | r/{p['sub']} | {t} | {p['gt_label']} |")
        L.append("")
    return L


def build_false_positives_lines(posts: list[dict]) -> list[str]:
    # §4 False Positives Detail
    L: list[str] = ["## 4. False Positives Detail", ""]
    fps = [p for p in posts if p['filter'] and p['gt_label'] in ('U', 'P')]
    if not fps:
        L += ["*(no false positives)*", ""]
    else:
        L += [
            f"Total false positives: **{len(fps)}** — posts dropped that were labeled USEFUL or PARTIAL.",
            "",
            "| Tupel | Sub | Rank | Filter | Label | Title |",
            "|---|---|---|---|---|---|",
        ]
        for p in sorted(fps, key=lambda x: (x['tupel_id'], x['sub'], x['rank'])):
            t = p['title'][:80] + ('…' if len(p['title']) > 80 else '')
            L.append(f"| {p['tupel_id']} | r/{p['sub']} | {p['rank']} | {p['filter']} | {p['gt_label']} | {t} |")
        L.append("")
    return L


def build_false_negatives_lines(posts: list[dict]) -> list[str]:
    # §5 False Negatives Summary
    tupel_groups = group_by_tupel(posts)

    L: list[str] = [
        "## 5. False Negatives Summary",
        "",
        "Garbage-labeled posts that survived all filters (topic-dependent garbage — not catchable structurally).",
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
    return L


# Build complete MD report string from annotated posts list
def build_report(posts: list[dict]) -> str:
    L: list[str] = []
    L += build_pipeline_spec_lines()
    L += build_aggregate_results_lines(posts)
    L += build_per_tupel_lines(posts)
    L += build_false_positives_lines(posts)
    L += build_false_negatives_lines(posts)
    return "\n".join(L)
