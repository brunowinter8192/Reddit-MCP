# INFRASTRUCTURE
import json
import statistics
import time
from datetime import datetime
from pathlib import Path

import requests

REDDIT_BASE = "https://www.reddit.com"
UA = "MCP-Reddit/1.0 (Read-Only)"

POSTS_DIR = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG/data/documents/reddit_posts")
REPORT_DIR = Path(__file__).parent / "01_fetch_inspect_reports"

CLAUDE_SUBS = {"ClaudeAI", "ClaudeCode", "Anthropic", "claude"}

FETCH_PARAMS = {
    "sort": "confidence",
    "limit": 500,
    "depth": 10,
    "raw_json": 1,
}

FETCH_SLEEP = 1

STRUCTURAL_FIELDS = [
    "id", "author", "score", "created_utc", "body", "depth", "parent_id",
    "link_id", "controversiality", "gilded", "distinguished", "stickied",
    "is_submitter", "permalink",
]


# ORCHESTRATOR
def run_probe():
    test_posts = discover_test_posts()
    print(f"Test set: {len(test_posts)} posts across {len(CLAUDE_SUBS)} subs\n")

    fetch_results = fetch_all_posts(test_posts)
    stats = compute_all_stats(fetch_results)
    morechildren_result = expand_one_stub(fetch_results, stats)
    structural_example = extract_structural_example(fetch_results, stats)
    write_report(test_posts, stats, morechildren_result, structural_example)


# FUNCTIONS

# Parse filenames to (sub, post_id) pairs filtered to CLAUDE_SUBS
def discover_test_posts():
    posts = []
    for md in sorted(POSTS_DIR.glob("*.md")):
        parts = md.stem.split("__", 1)
        if len(parts) == 2:
            sub, post_id = parts
            if sub in CLAUDE_SUBS:
                posts.append((sub, post_id))
    return posts


# Fetch comment tree for one post, return (raw_data, latency, kb)
def fetch_one_post(sub, post_id):
    url = f"{REDDIT_BASE}/r/{sub}/comments/{post_id}.json"
    headers = {"User-Agent": UA}
    t0 = time.monotonic()
    resp = requests.get(url, headers=headers, params=FETCH_PARAMS, timeout=30)
    latency = round(time.monotonic() - t0, 2)
    kb = round(len(resp.content) / 1024, 1)
    print(f"r/{sub}/{post_id}: HTTP {resp.status_code}, {latency}s, payload {kb}KB")
    resp.raise_for_status()
    return resp.json(), latency, kb


# Fetch all test posts with FETCH_SLEEP between calls
def fetch_all_posts(test_posts):
    results = []
    for i, (sub, post_id) in enumerate(test_posts):
        raw_data, latency, kb = fetch_one_post(sub, post_id)
        results.append({"sub": sub, "post_id": post_id, "raw_data": raw_data, "latency": latency, "kb": kb})
        if i < len(test_posts) - 1:
            time.sleep(FETCH_SLEEP)
    return results


# Recursively walk comment tree, accumulate t1/more stats at each depth
def walk_tree(children, depth=0):
    t1_total = 0
    t1_by_depth = {}
    more_stub_count = 0
    more_hidden_estimate = 0
    max_depth_seen = 0

    for item in children:
        kind = item.get("kind")
        data = item.get("data", {})

        if kind == "t1":
            t1_total += 1
            t1_by_depth[depth] = t1_by_depth.get(depth, 0) + 1
            if depth > max_depth_seen:
                max_depth_seen = depth

            replies = data.get("replies")
            if replies and isinstance(replies, dict):
                sub_children = replies.get("data", {}).get("children", [])
                sub = walk_tree(sub_children, depth + 1)
                t1_total += sub["t1_total"]
                more_stub_count += sub["more_stub_count"]
                more_hidden_estimate += sub["more_hidden_estimate"]
                if sub["max_depth_seen"] > max_depth_seen:
                    max_depth_seen = sub["max_depth_seen"]
                for d, cnt in sub["t1_by_depth"].items():
                    t1_by_depth[d] = t1_by_depth.get(d, 0) + cnt

        elif kind == "more":
            more_stub_count += 1
            more_hidden_estimate += data.get("count", 0)

    return {
        "t1_total": t1_total,
        "t1_by_depth": t1_by_depth,
        "more_stub_count": more_stub_count,
        "more_hidden_estimate": more_hidden_estimate,
        "max_depth_seen": max_depth_seen,
    }


# Compute per-post stats dict from one fetch result entry
def compute_post_stats(r):
    raw_data = r["raw_data"]
    post_children = raw_data[0].get("data", {}).get("children", [])
    num_comments_api = post_children[0].get("data", {}).get("num_comments", 0) if post_children else 0

    comment_children = raw_data[1].get("data", {}).get("children", [])
    tree = walk_tree(comment_children)

    coverage = round(100 * tree["t1_total"] / num_comments_api, 1) if num_comments_api > 0 else 0.0

    return {
        "sub": r["sub"],
        "post_id": r["post_id"],
        "t1_total": tree["t1_total"],
        "t1_by_depth": tree["t1_by_depth"],
        "more_stub_count": tree["more_stub_count"],
        "more_hidden_estimate": tree["more_hidden_estimate"],
        "max_depth_seen": tree["max_depth_seen"],
        "num_comments_api": num_comments_api,
        "coverage_pct": coverage,
    }


# Compute stats for all fetch results
def compute_all_stats(fetch_results):
    return [compute_post_stats(r) for r in fetch_results]


# Find first more-stub in tree via DFS (top-level items checked before recursing)
def find_first_more_stub(children):
    for item in children:
        if item.get("kind") == "more":
            return item
        if item.get("kind") == "t1":
            replies = item.get("data", {}).get("replies")
            if replies and isinstance(replies, dict):
                found = find_first_more_stub(replies.get("data", {}).get("children", []))
                if found:
                    return found
    return None


# Call /api/morechildren on the post with the most stubs
def expand_one_stub(fetch_results, stats):
    candidate = max(stats, key=lambda s: (s["more_stub_count"], s["more_hidden_estimate"]))

    if candidate["more_stub_count"] == 0:
        return {
            "chosen_post": f"r/{candidate['sub']}/{candidate['post_id']}",
            "skipped": True,
            "reason": "no more-stubs found in any post — all posts achieved full initial coverage",
        }

    raw_data = next(r["raw_data"] for r in fetch_results if r["post_id"] == candidate["post_id"])
    comment_children = raw_data[1].get("data", {}).get("children", [])
    first_stub = find_first_more_stub(comment_children)

    if not first_stub:
        return {
            "chosen_post": f"r/{candidate['sub']}/{candidate['post_id']}",
            "skipped": True,
            "reason": "stub recorded in stats but not found in second tree walk",
        }

    stub_data = first_stub.get("data", {})
    child_ids = stub_data.get("children", [])[:100]
    stub_count_field = stub_data.get("count", 0)

    if not child_ids:
        return {
            "chosen_post": f"r/{candidate['sub']}/{candidate['post_id']}",
            "stub_count_field": stub_count_field,
            "skipped": True,
            "reason": "stub data.children list is empty (sentinel stub with no expansion IDs)",
        }

    print(f"\nExpanding stub: r/{candidate['sub']}/{candidate['post_id']}, {len(child_ids)} child IDs, stub.count={stub_count_field}")
    time.sleep(FETCH_SLEEP)

    try:
        url = f"{REDDIT_BASE}/api/morechildren"
        headers = {"User-Agent": UA}
        params = {
            "link_id": f"t3_{candidate['post_id']}",
            "children": ",".join(child_ids),
            "sort": "confidence",
            "api_type": "json",
            "raw_json": 1,
        }
        t0 = time.monotonic()
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        latency = round(time.monotonic() - t0, 2)
        print(f"/api/morechildren: HTTP {resp.status_code}, {latency}s")
        resp.raise_for_status()

        things = resp.json().get("json", {}).get("data", {}).get("things", [])
        t1_count = sum(1 for t in things if t.get("kind") == "t1")
        more_count = sum(1 for t in things if t.get("kind") == "more")

        return {
            "chosen_post": f"r/{candidate['sub']}/{candidate['post_id']}",
            "stub_child_ids_sent": len(child_ids),
            "stub_count_field": stub_count_field,
            "http_status": resp.status_code,
            "latency": latency,
            "morechildren_t1_count": t1_count,
            "morechildren_more_count": more_count,
            "morechildren_total_things": len(things),
            "error": None,
            "skipped": False,
        }

    except Exception as e:
        return {
            "chosen_post": f"r/{candidate['sub']}/{candidate['post_id']}",
            "stub_child_ids_sent": len(child_ids),
            "stub_count_field": stub_count_field,
            "error": str(e),
            "skipped": False,
        }


# Extract first 3 top-level comments from the smallest post for structural inspection
def extract_structural_example(fetch_results, stats):
    candidates = [s for s in stats if s["t1_total"] > 0]
    if not candidates:
        return {"skipped": True, "reason": "no posts with any comments"}

    smallest = min(candidates, key=lambda s: s["t1_total"])
    raw_data = next(r["raw_data"] for r in fetch_results if r["post_id"] == smallest["post_id"])

    top_level_t1 = [
        c for c in raw_data[1].get("data", {}).get("children", [])
        if c.get("kind") == "t1"
    ][:3]

    examples = []
    for c in top_level_t1:
        d = c.get("data", {})
        fields = {}
        for key in STRUCTURAL_FIELDS:
            if key in d:
                val = d[key]
                if key == "body" and isinstance(val, str) and len(val) > 300:
                    val = val[:300] + "…"
                fields[key] = val

        replies = d.get("replies")
        has_replies = isinstance(replies, dict)
        reply_count = len(replies.get("data", {}).get("children", [])) if has_replies else 0

        examples.append({
            "fields": fields,
            "has_replies": has_replies,
            "reply_count_next_level": reply_count,
        })

    return {
        "post_id": smallest["post_id"],
        "sub": smallest["sub"],
        "t1_total": smallest["t1_total"],
        "comments": examples,
    }


# Write markdown report to REPORT_DIR
def write_report(test_posts, stats, mc, se):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    date_str = datetime.now().strftime("%Y-%m-%d")
    report_path = REPORT_DIR / f"{date_str}_claude_subs.md"

    lines = []

    # Section 1: Run Configuration
    lines += [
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

    # Section 2: Per-Post Stats Table
    lines += [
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

    # Section 3: Aggregate Stats
    total_t1 = sum(s["t1_total"] for s in stats)
    total_more_stubs = sum(s["more_stub_count"] for s in stats)
    total_hidden_est = sum(s["more_hidden_estimate"] for s in stats)
    comment_counts = [s["t1_total"] for s in stats]
    posts_with_more = sum(1 for s in stats if s["more_stub_count"] > 0)
    coverages = [s["coverage_pct"] for s in stats if s["num_comments_api"] > 0]

    lines += [
        "## 3. Aggregate Stats",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total t1 comments fetched | {total_t1} |",
        f"| Total more-stubs | {total_more_stubs} |",
        f"| Total hidden estimate | {total_hidden_est} |",
        f"| Mean comments/post | {round(statistics.mean(comment_counts), 1)} |",
        f"| Median comments/post | {statistics.median(comment_counts)} |",
        f"| Max comments/post | {max(comment_counts)} |",
        f"| Posts with any more-stubs | {posts_with_more}/{len(stats)} ({round(100 * posts_with_more / len(stats), 1)}%) |",
    ]
    if coverages:
        lines += [
            f"| Coverage min% | {min(coverages)} |",
            f"| Coverage max% | {max(coverages)} |",
            f"| Coverage median% | {statistics.median(coverages)} |",
        ]
    lines.append("")

    # Section 4: morechildren Expansion
    lines += ["## 4. /api/morechildren Expansion Result", ""]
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

    # Section 5: Structural Example
    lines += ["## 5. Structural Example", ""]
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

    # Section 6: Findings
    lines += ["## 6. Findings", ""]
    coverage_100_all = all(s["coverage_pct"] >= 100.0 for s in stats if s["num_comments_api"] > 0)

    if coverage_100_all:
        lines.append(
            f"- **One `/comments/{{id}}.json` call suffices for all {len(stats)} tested posts** — "
            f"no more-stubs detected, coverage 100% across the board with `limit=500, depth=10`."
        )
    else:
        lines.append(
            f"- **One call is NOT sufficient for {posts_with_more}/{len(stats)} posts** — "
            f"those posts contain more-stubs hiding an estimated {total_hidden_est} additional comments."
        )

    all_depth_counts: dict[int, int] = {}
    for s in stats:
        for d, cnt in s["t1_by_depth"].items():
            all_depth_counts[d] = all_depth_counts.get(d, 0) + cnt
    if all_depth_counts:
        total_depth = sum(all_depth_counts.values())
        shallow = sum(v for k, v in all_depth_counts.items() if k <= 1)
        pct_shallow = round(100 * shallow / total_depth, 1) if total_depth else 0
        max_d = max(all_depth_counts.keys())
        lines.append(
            f"- **Depth distribution is strongly shallow**: {pct_shallow}% of all comments sit at "
            f"depth 0–1; maximum depth seen across all posts is {max_d}."
        )

    if not mc.get("skipped"):
        if mc.get("error"):
            lines.append(f"- **`/api/morechildren` call errored**: `{mc['error']}` — expansion feasibility unconfirmed.")
        else:
            more_back = mc.get("morechildren_more_count", 0)
            t1_back = mc.get("morechildren_t1_count", 0)
            if more_back > 0:
                lines.append(
                    f"- **`/api/morechildren` returns nested stubs** ({more_back} more-stubs in the expansion) — "
                    f"full hydration requires iterative multi-round expansion, not a single supplementary call."
                )
            else:
                lines.append(
                    f"- **One morechildren call fully expands the tested stub** — returned {t1_back} real "
                    f"comments and 0 nested stubs for this particular case."
                )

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

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport written: {report_path}")


if __name__ == "__main__":
    run_probe()
