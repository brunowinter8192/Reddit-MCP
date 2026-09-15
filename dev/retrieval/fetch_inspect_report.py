# INFRASTRUCTURE
import json
import statistics
from datetime import datetime
from pathlib import Path

from fetch_inspect_tree import FETCH_SLEEP

REPORT_DIR = Path(__file__).parent / "md"


# FUNCTIONS
def build_run_config_lines(test_posts):
    # Section 1: Run Configuration
    return [
        "# Reddit Comments API Probe — Claude Subs",
        "",
        "## 1. Run Configuration",
        "",
        "| Item | Value |",
        "|---|---|",
        "| Endpoint pattern | `GET https://www.reddit.com/r/{sub}/comments/{post_id}.json` |",
        "| Params | `sort=confidence, limit=500, depth=10, raw_json=1` |",
        f"| Test set | {len(test_posts)} posts — subs: ClaudeAI, ClaudeCode, Anthropic, claude |",
        f"| Sleep between calls | {FETCH_SLEEP}s |",
        f"| Run timestamp | {datetime.now().isoformat()} |",
        "| User-Agent | `MCP-Reddit/1.0 (Read-Only)` |",
        "",
    ]


def build_stats_table_lines(stats):
    # Section 2: Per-Post Stats Table
    lines = [
        "## 2. Per-Post Stats Table",
        "",
        "| sub | post_id | t1_total | more_stubs | hidden_est | max_depth | num_comments_api | coverage_% |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for s in stats:
        lines.append(
            f"| {s['sub']} | {s['post_id']} | {s['t1_total']} | {s['more_stub_count']} "
            f"| {s['more_hidden_estimate']} | {s['max_depth_seen']} | {s['num_comments_api']} | {s['coverage_pct']} |"
        )
    lines.append("")
    return lines


def compute_aggregate_stats(stats):
    return {
        "total_t1": sum(s["t1_total"] for s in stats),
        "total_more_stubs": sum(s["more_stub_count"] for s in stats),
        "total_hidden_est": sum(s["more_hidden_estimate"] for s in stats),
        "comment_counts": [s["t1_total"] for s in stats],
        "posts_with_more": sum(1 for s in stats if s["more_stub_count"] > 0),
        "coverages": [s["coverage_pct"] for s in stats if s["num_comments_api"] > 0],
    }


def build_aggregate_lines(stats, agg):
    # Section 3: Aggregate Stats
    lines = [
        "## 3. Aggregate Stats",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total t1 comments fetched | {agg['total_t1']} |",
        f"| Total more-stubs | {agg['total_more_stubs']} |",
        f"| Total hidden estimate | {agg['total_hidden_est']} |",
        f"| Mean comments/post | {round(statistics.mean(agg['comment_counts']), 1)} |",
        f"| Median comments/post | {statistics.median(agg['comment_counts'])} |",
        f"| Max comments/post | {max(agg['comment_counts'])} |",
        f"| Posts with any more-stubs | {agg['posts_with_more']}/{len(stats)} ({round(100 * agg['posts_with_more'] / len(stats), 1)}%) |",
    ]
    if agg["coverages"]:
        lines += [
            f"| Coverage min% | {min(agg['coverages'])} |",
            f"| Coverage max% | {max(agg['coverages'])} |",
            f"| Coverage median% | {statistics.median(agg['coverages'])} |",
        ]
    lines.append("")
    return lines


def build_morechildren_lines(mc):
    # Section 4: morechildren Expansion
    lines = ["## 4. /api/morechildren Expansion Result", ""]
    if mc.get("skipped"):
        lines.append(f"**Skipped:** {mc.get('reason', 'N/A')}")
    else:
        lines += [
            "| Item | Value |",
            "|---|---|",
            f"| Chosen post | `{mc['chosen_post']}` |",
            f"| Stub child IDs sent | {mc.get('stub_child_ids_sent', 'N/A')} |",
            f"| Stub `data.count` field | {mc.get('stub_count_field', 'N/A')} |",
            f"| HTTP status | {mc.get('http_status', 'N/A')} |",
            f"| Latency | {mc.get('latency', 'N/A')}s |",
            f"| `morechildren_t1_count` | {mc.get('morechildren_t1_count', 'N/A')} |",
            f"| `morechildren_more_count` | {mc.get('morechildren_more_count', 'N/A')} |",
            f"| `morechildren_total_things` | {mc.get('morechildren_total_things', 'N/A')} |",
        ]
        if mc.get("error"):
            lines.append(f"| Error | `{mc['error']}` |")
        lines.append("")

        if mc.get("error"):
            lines.append(f"**Call failed:** `{mc['error']}`. Expansion feasibility unconfirmed from this run.")
        else:
            t1_back = mc.get("morechildren_t1_count", 0)
            more_back = mc.get("morechildren_more_count", 0)
            total_things = mc.get("morechildren_total_things", 0)
            lines.append(
                f"**Commentary:** Call returned {total_things} things: {t1_back} real comments (`t1`) "
                f"and {more_back} additional more-stubs."
            )
            if more_back > 0:
                lines.append(
                    f"The {more_back} nested more-stubs mean a single morechildren call does NOT close "
                    f"the gap — iterative multi-round expansion is required for full hydration."
                )
            else:
                lines.append(
                    f"Zero nested more-stubs returned — one morechildren call fully expands this stub."
                )
    lines.append("")
    return lines


def build_structural_example_lines(se):
    # Section 5: Structural Example
    lines = ["## 5. Structural Example", ""]
    if se.get("skipped"):
        lines.append(f"**Skipped:** {se.get('reason', 'N/A')}")
    else:
        lines.append(
            f"Smallest post: `r/{se['sub']}/{se['post_id']}` ({se['t1_total']} total t1 comments). "
            f"First 3 top-level t1 items:"
        )
        lines.append("")
        for i, c in enumerate(se["comments"], 1):
            lines += [f"### Comment {i}", "", "```yaml"]
            for k, v in c["fields"].items():
                lines.append(f"{k}: {json.dumps(v) if isinstance(v, str) else v}")
            lines += [
                f"has_replies: {c['has_replies']}",
                f"reply_count_next_level: {c['reply_count_next_level']}",
                "```",
                "",
            ]
    return lines


def build_coverage_summary_lines(stats, posts_with_more, total_hidden_est):
    coverage_100_all = all(s["coverage_pct"] >= 100.0 for s in stats if s["num_comments_api"] > 0)

    if coverage_100_all:
        lines = [
            f"- **One `/comments/{{id}}.json` call suffices for all {len(stats)} tested posts** — "
            f"no more-stubs detected, coverage 100% across the board with `limit=500, depth=10`."
        ]
    else:
        lines = [
            f"- **One call is NOT sufficient for {posts_with_more}/{len(stats)} posts** — "
            f"those posts contain more-stubs hiding an estimated {total_hidden_est} additional comments."
        ]
    return lines, coverage_100_all


def build_depth_distribution_lines(stats):
    all_depth_counts: dict[int, int] = {}
    for s in stats:
        for d, cnt in s["t1_by_depth"].items():
            all_depth_counts[d] = all_depth_counts.get(d, 0) + cnt
    if not all_depth_counts:
        return []
    total_depth = sum(all_depth_counts.values())
    shallow = sum(v for k, v in all_depth_counts.items() if k <= 1)
    pct_shallow = round(100 * shallow / total_depth, 1) if total_depth else 0
    max_d = max(all_depth_counts.keys())
    return [
        f"- **Depth distribution is strongly shallow**: {pct_shallow}% of all comments sit at "
        f"depth 0–1; maximum depth seen across all posts is {max_d}."
    ]


def build_morechildren_finding_lines(mc):
    if mc.get("skipped"):
        return []
    if mc.get("error"):
        return [f"- **`/api/morechildren` call errored**: `{mc['error']}` — expansion feasibility unconfirmed."]
    more_back = mc.get("morechildren_more_count", 0)
    t1_back = mc.get("morechildren_t1_count", 0)
    if more_back > 0:
        return [
            f"- **`/api/morechildren` returns nested stubs** ({more_back} more-stubs in the expansion) — "
            f"full hydration requires iterative multi-round expansion, not a single supplementary call."
        ]
    return [
        f"- **One morechildren call fully expands the tested stub** — returned {t1_back} real "
        f"comments and 0 nested stubs for this particular case."
    ]


def build_findings_lines(stats, mc, posts_with_more, total_hidden_est, coverages):
    # Section 6: Findings
    lines = ["## 6. Findings", ""]
    coverage_lines, coverage_100_all = build_coverage_summary_lines(stats, posts_with_more, total_hidden_est)
    lines += coverage_lines
    lines += build_depth_distribution_lines(stats)
    lines += build_morechildren_finding_lines(mc)

    lines.append(
        "- **Comment fields are sufficient for MD indexing**: each `t1` item provides `id`, `author`, "
        "`score`, `body`, `created_utc`, `depth`, `parent_id`, `link_id`, `permalink`, `controversiality`, "
        "`stickied`, `is_submitter` — all metadata needed for rich comment-as-chunk documents."
    )

    if coverages:
        median_cov = statistics.median(coverages)
        lines.append(
            f"- **Coverage range across posts**: min {min(coverages)}% / median {median_cov}% / "
            f"max {max(coverages)}% — "
            + ("all posts reached 100% in the initial call." if coverage_100_all
               else "posts with high comment counts fall well below 100%, requiring multi-call expansion for complete ingestion.")
        )
    lines.append("")
    return lines


# Write markdown report to REPORT_DIR
def write_report(test_posts, stats, mc, se):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    report_path = REPORT_DIR / f"05_{date_str}_claude_subs.md"

    agg = compute_aggregate_stats(stats)

    lines = []
    lines += build_run_config_lines(test_posts)
    lines += build_stats_table_lines(stats)
    lines += build_aggregate_lines(stats, agg)
    lines += build_morechildren_lines(mc)
    lines += build_structural_example_lines(se)
    lines += build_findings_lines(stats, mc, agg["posts_with_more"], agg["total_hidden_est"], agg["coverages"])

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport written: {report_path}")
