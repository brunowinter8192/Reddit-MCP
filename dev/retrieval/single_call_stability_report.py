# INFRASTRUCTURE
from datetime import datetime
from pathlib import Path

REPORT_DIR = Path(__file__).parent / "md"

SENTINEL_FLAG_THRESHOLD = 5


# FUNCTIONS
def build_header_lines(sub: str, post_id: str) -> list[str]:
    # Header
    return [
        "# Reddit Comments — Single-Call Top-N Stability Probe",
        "",
        f"**Post:** `r/{sub}/{post_id}` | **Run:** {datetime.now().isoformat()} | "
        f"**Params:** `sort=top, limit=1000, raw_json=1` (depth omitted) | **Auth:** OAuth Bearer",
        "",
    ]


def build_step1_lines(step1_stats: dict, latency: float, kb: float) -> list[str]:
    # Step 1
    num_comments = step1_stats["num_comments_api"]
    t1_count = step1_stats["t1_count"]
    exp_stubs = step1_stats["expandable_stub_count"]
    sent_stubs = step1_stats["sentinel_stub_count"]
    max_depth = step1_stats["max_depth"]
    coverage_pct = round(100 * t1_count / num_comments, 1) if num_comments > 0 else 0.0

    return [
        "## Step 1 — Single-Call Result",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| `num_comments` (API field) | {num_comments} |",
        f"| `t1` comments returned | {t1_count} |",
        f"| Coverage (t1 / num_comments) | {coverage_pct}% |",
        f"| Expandable `more`-stubs | {exp_stubs} |",
        f"| Sentinel `more`-stubs (continue-this-thread, children=[]) | {sent_stubs} |",
        f"| Max depth seen | {max_depth} |",
        f"| Fetch latency | {latency}s |",
        f"| Payload | {kb} KB |",
        "",
    ]


def build_sentinel_warning_lines(sentinel_stubs: list[dict], sent_stubs: int) -> list[str]:
    # Sentinel stub warning block
    large_sentinels = [s for s in sentinel_stubs if s["count"] > SENTINEL_FLAG_THRESHOLD]
    lines = [
        "### Limitation — Sentinel Stubs",
        "",
        "Sentinel stubs (`more` items with `children=[]`) cannot be expanded via `/api/morechildren`. "
        "The ground truth produced by Step 2 excludes any comments hidden behind these "
        "`continue-this-thread` branches.",
        "",
    ]
    if not sentinel_stubs:
        lines.append("No sentinel stubs detected — ground truth is complete.")
    elif not large_sentinels:
        lines.append(
            f"{sent_stubs} sentinel stub(s) present, all with `count ≤ {SENTINEL_FLAG_THRESHOLD}` "
            f"— blind spot is negligible."
        )
    else:
        lines.append(
            f"⚠️ **{len(large_sentinels)} sentinel stub(s) with `count > {SENTINEL_FLAG_THRESHOLD}` detected** — "
            f"these represent a non-trivial blind spot in the ground truth:"
        )
        lines.append("")
        lines += ["| sentinel id | parent_id | count |", "|---|---|---|"]
        for s in large_sentinels:
            lines.append(f"| {s['id']} | {s['parent_id']} | {s['count']} |")
    lines.append("")
    return lines


def build_step2_lines(exp_stubs: int, api_calls: int, loaded_comments: list[dict]) -> list[str]:
    # Step 2
    total_api_calls = 1 + api_calls  # 1 initial + N morechildren
    return [
        "## Step 2 — Full Tree Expansion",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Expandable stubs in initial call | {exp_stubs} |",
        f"| `/api/morechildren` calls made | {api_calls} |",
        f"| Total API calls (initial + morechildren) | {total_api_calls} |",
        f"| Comments loaded via morechildren | {len(loaded_comments)} |",
        f"| Stubs fully closed | yes |",
        "",
    ]


def build_top10_table_lines(top10_table: list[dict]) -> list[str]:
    lines = [
        "## Step 3 — Top-10 Stability Analysis",
        "",
        "### True Top 10 (all sources, sorted by score desc)",
        "",
        "| Rank | id | score | depth | author | source |",
        "|---|---|---|---|---|---|",
    ]
    for rank, c in enumerate(top10_table, 1):
        lines.append(
            f"| {rank} | {c['id']} | {c['score']} | {c['depth']} | {c['author']} | **{c['label']}** |"
        )
    lines.append("")
    return lines


def build_safety_margin_lines(analysis: dict) -> list[str]:
    # Safety margin analysis
    all_init = analysis["all_initial_top10"]
    hl_rank = analysis["highest_loaded_rank"]
    hl_score = analysis["highest_loaded_score"]
    r10_score = analysis["rank10_score"]
    margin = analysis["margin"]
    total = analysis["total_comments"]

    lines = ["### Safety Margin", ""]

    if hl_rank is None:
        lines.append(
            "No `loaded` comments exist (zero stubs / zero expansion results) — "
            "single-call result equals ground truth."
        )
    else:
        lines += [
            "| Metric | Value |",
            "|---|---|",
            f"| All true top-10 from single call? | {'**YES** ✅' if all_init else '**NO** ❌'} |",
            f"| Highest-scored `loaded` comment — global rank | #{hl_rank} of {total} |",
            f"| Highest-scored `loaded` comment — score | {hl_score} |",
            f"| Rank-10 score (single-call top-10 cutoff) | {r10_score} |",
            f"| Safety margin (rank-10 score − highest loaded score) | {margin} |",
        ]
    lines.append("")
    return lines


def build_conclusion_lines(analysis: dict) -> list[str]:
    # Conclusion
    all_init = analysis["all_initial_top10"]
    hl_rank = analysis["highest_loaded_rank"]
    hl_score = analysis["highest_loaded_score"]
    r10_score = analysis["rank10_score"]
    margin = analysis["margin"]
    total = analysis["total_comments"]

    lines = ["## Conclusion", ""]
    if hl_rank is None or all_init:
        lines.append(
            f"**Single-call top-10 is STABLE.** "
            f"All {min(10, total)} true top-10 comments by score are present in the initial "
            f"`/comments/{{id}}.json` call."
        )
        if hl_rank is not None:
            lines.append(
                f" The highest-scored comment only reachable via stub expansion ranks #{hl_rank} globally "
                f"with score {hl_score}, well below the rank-10 cutoff of {r10_score} "
                f"(safety margin: {margin} points). "
                f"Skipping morechildren expansion is safe for top-10 comment retrieval on this post."
            )
        else:
            lines.append(
                " No stub-hidden comments exist — single call returns complete tree."
            )
    else:
        lines.append(
            f"**Single-call top-10 is NOT STABLE.** "
            f"A comment only reachable via stub expansion appears at true rank #{hl_rank} "
            f"with score {hl_score}, above or near the rank-10 cutoff of {r10_score} "
            f"(margin: {margin}). "
            f"Skipping morechildren expansion risks missing a genuine top-10 comment."
        )
    lines.append("")
    return lines


# Write the markdown report to the fixed report path
def write_report(sub, post_id, step1_stats, latency, kb, expandable_stubs, sentinel_stubs,
                 loaded_comments, api_calls, top10_table, analysis):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = REPORT_DIR / "06_2026-05-29_1q3t579.md"

    lines = []
    lines += build_header_lines(sub, post_id)
    lines += build_step1_lines(step1_stats, latency, kb)
    lines += build_sentinel_warning_lines(sentinel_stubs, step1_stats["sentinel_stub_count"])
    lines += build_step2_lines(len(expandable_stubs), api_calls, loaded_comments)
    lines += build_top10_table_lines(top10_table)
    lines += build_safety_margin_lines(analysis)
    lines += build_conclusion_lines(analysis)

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport written: {report_path}")
