#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import statistics
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
CLI = str(PROJECT_ROOT / "cli.py")
VENV_PYTHON = sys.executable   # use whatever python runs this script
REPORT_DIR = Path(__file__).parent / "md"

QUERIES = [
    "claude",
    "fastapi",
    "context window",
    "/btw",
    "machine learning",
    "rust async tokio",
    "tshirts socks",
]

SUBREDDITS = [
    "claudeai",
    "python",
    "fastapi",
    "rust",
    "rag",
]

USERS = [
    "spez",
    "AutoModerator",
    "GoldenSwagSage",
]

POSTS = [
    ("claudeai", "1tfjja8"),   # ~52 comments — context tools post
    ("claudeai", "1tob45x"),   # ~188 comments — leaderboard post
    # third post fetched dynamically from r/rag at runtime
]

COMMENT_FILTER_VARIANTS = [
    {},
    {"--filter-spam": None},
    {"--min-length": "80"},
    {"--filter-spam": None, "--min-length": "80"},
]

ITEM_PATTERNS = {
    "search_posts":      (r"Found (\d+) posts", r"^Title:"),
    "search_subreddit":  (r"Found (\d+) posts", r"^Title:"),
    "search_subreddits": (r"Found (\d+) subreddits", r"^Name: r/"),
    "get_hot_posts":     (r"Found (\d+) posts", r"^Title:"),
    "get_top_posts":     (r"Found (\d+) posts", r"^Title:"),
    "get_rising_posts":  (r"Found (\d+) posts", r"^Title:"),
    "get_new_posts":     (r"Found (\d+) posts", r"^Title:"),
    "get_user_posts":    (r"Found (\d+) posts", r"^Title:"),
    "get_user_comments": (r"Found (\d+) comments", r"^Subreddit: r/"),
    "get_post_comments": (None, r"\[-?\d+ \| "),
}


# ORCHESTRATOR

# Run full probe matrix, aggregate results, write report
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Probe start: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    results = []
    results.extend(probe_search_posts())
    results.extend(probe_search_subreddit())
    results.extend(probe_search_subreddits())
    results.extend(probe_hot_posts())
    results.extend(probe_top_posts())
    results.extend(probe_rising_posts())
    results.extend(probe_new_posts())
    results.extend(probe_user_posts())
    results.extend(probe_user_comments())
    results.extend(probe_post_comments())
    agg = aggregate_by_tool(results)
    report_path = REPORT_DIR / f"01_{datetime.now().strftime('%Y-%m-%d')}_max_payload.md"
    write_report(results, agg, report_path)
    print(f"\nReport: {report_path}", flush=True)


# FUNCTIONS

# Execute one CLI call; sleep 1s rate cushion after each
def run_call(tool: str, args: list[str]) -> dict:
    cmd = [VENV_PYTHON, CLI, tool] + args
    t0 = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    latency = round(time.time() - t0, 2)
    time.sleep(1)
    return {"returncode": proc.returncode, "output": proc.stdout,
            "error": proc.stderr.strip(), "latency_seconds": latency,
            "output_size_bytes": len(proc.stdout.encode("utf-8"))}


# Parse item count from tool output using tool-specific regex patterns
def count_items(tool: str, output: str) -> tuple[int, str]:
    if not output.strip():
        return 0, "empty output"
    header_re, item_re = ITEM_PATTERNS[tool]
    item_count = len(re.findall(item_re, output, re.MULTILINE))
    if header_re is None:
        return item_count, ""
    m = re.search(header_re, output)
    header_count = int(m.group(1)) if m else None
    if header_count is None:
        return item_count, "no header count"
    if item_count != header_count:
        return header_count, f"item_re={item_count} vs header={header_count}"
    return header_count, ""


# Assemble result row from a completed run_call
def build_result(tool: str, input_id: str, requested: int, call: dict) -> dict:
    base = {"tool": tool, "input_id": input_id, "requested_limit": requested,
            "output_size_bytes": call["output_size_bytes"],
            "latency_seconds": call["latency_seconds"], "effective_cap_hit": False}
    if call["returncode"] != 0:
        return {**base, "returned_count": 0,
                "notes": f"CRASH: {call['error'][:180]}" if call["error"] else "non-zero exit"}
    out = call["output"]
    for phrase, note in [("Post not found.", "stale: post not found"),
                         ("No posts found.", "no results"),
                         ("No comments found.", "no results"),
                         ("No subreddits found.", "no results")]:
        if phrase in out:
            return {**base, "returned_count": 0, "notes": note}
    count, anomaly = count_items(tool, out)
    return {**base, "returned_count": count, "notes": anomaly,
            "effective_cap_hit": count >= requested}


# Run a tool across a list of (input_id, extra_args) pairs at given limit
def _probe_tool(tool: str, argsets: list[tuple[str, list[str]]], requested: int) -> list[dict]:
    print(f"probe_{tool} ...", flush=True)
    results = []
    for input_id, args in argsets:
        call = run_call(tool, args + ["--limit", str(requested)])
        r = build_result(tool, input_id, requested, call)
        results.append(r)
        note = f" [{r['notes'][:50]}]" if r["notes"] else ""
        print(f"  {input_id}: {r['returned_count']}  ({r['latency_seconds']}s){note}", flush=True)
    return results


# Probe search_posts: 7 queries × --limit 100
def probe_search_posts() -> list[dict]:
    return _probe_tool("search_posts", [(f"q={q!r}", [q]) for q in QUERIES], 100)


# Probe search_subreddit: 7 queries × 2 subreddits × --limit 100
def probe_search_subreddit() -> list[dict]:
    return _probe_tool("search_subreddit",
                       [(f"{s}/q={q!r}", [s, q]) for s in ("claudeai", "python") for q in QUERIES], 100)


# Probe search_subreddits: 7 queries × --limit 100 (crash-tolerant via build_result)
def probe_search_subreddits() -> list[dict]:
    return _probe_tool("search_subreddits", [(f"q={q!r}", [q]) for q in QUERIES], 100)


# Probe get_hot_posts: 5 subreddits × --limit 100
def probe_hot_posts() -> list[dict]:
    return _probe_tool("get_hot_posts", [(f"sub={s}", [s]) for s in SUBREDDITS], 100)


# Probe get_top_posts: 5 subreddits × --time-filter month × --limit 100
def probe_top_posts() -> list[dict]:
    return _probe_tool("get_top_posts",
                       [(f"sub={s}", [s, "--time-filter", "month"]) for s in SUBREDDITS], 100)


# Probe get_rising_posts: 5 subreddits × --limit 100
def probe_rising_posts() -> list[dict]:
    return _probe_tool("get_rising_posts", [(f"sub={s}", [s]) for s in SUBREDDITS], 100)


# Probe get_new_posts: 5 subreddits × --limit 100
def probe_new_posts() -> list[dict]:
    return _probe_tool("get_new_posts", [(f"sub={s}", [s]) for s in SUBREDDITS], 100)


# Probe get_user_posts: 3 users × --limit 100
def probe_user_posts() -> list[dict]:
    return _probe_tool("get_user_posts", [(f"user={u}", [u]) for u in USERS], 100)


# Probe get_user_comments: 3 users × --limit 100
def probe_user_comments() -> list[dict]:
    return _probe_tool("get_user_comments", [(f"user={u}", [u]) for u in USERS], 100)


# Fetch first post_id from r/rag for the dynamic low-traffic 3rd probe post
def _fetch_dynamic_post() -> tuple[str, str] | None:
    call = run_call("get_new_posts", ["rag", "--limit", "25"])
    if call["returncode"] != 0:
        return None
    ids = re.findall(r"^ID: (\w+)", call["output"], re.MULTILINE)
    return ("rag", ids[0]) if ids else None


# Convert filter-variant flags dict to a readable label string
def _variant_label(flags: dict) -> str:
    if not flags:
        return "default"
    return "+".join(k.lstrip("-") + (f"={v}" if v is not None else "") for k, v in flags.items())


# Probe get_post_comments: 3 posts × 4 filter variants × --limit 500
def probe_post_comments() -> list[dict]:
    print("probe_post_comments ...", flush=True)
    third = _fetch_dynamic_post()
    print(f"  3rd post: {third or 'fetch failed — using 2 posts'}", flush=True)
    posts = list(POSTS) + ([third] if third else [])
    results = []
    for sub, post_id in posts:
        for flags in COMMENT_FILTER_VARIANTS:
            extra: list[str] = [item for k, v in flags.items()
                                 for item in ([k] if v is None else [k, v])]
            call = run_call("get_post_comments", [sub, post_id, "--limit", "500"] + extra)
            vlabel = _variant_label(flags)
            r = build_result("get_post_comments", f"{sub}/{post_id}/{vlabel}", 500, call)
            if call["returncode"] == 0:
                m = re.search(r"Comments: (\d+)", call["output"])
                if m and int(m.group(1)) > r["returned_count"]:
                    delta = f"post_total={m.group(1)}; returned={r['returned_count']} (MIN_SCORE=3+depth)"
                    r["notes"] = (r["notes"] + "; " + delta).lstrip("; ")
            results.append(r)
            print(f"  {sub}/{post_id} [{vlabel}]: {r['returned_count']}  ({r['latency_seconds']}s)", flush=True)
    return results


# Compute per-tool aggregate statistics across all result rows
def aggregate_by_tool(results: list[dict]) -> dict:
    by_tool: dict[str, list] = {}
    for r in results:
        by_tool.setdefault(r["tool"], []).append(r)
    return {
        tool: {
            "calls": len(rows),
            "avg_returned": round(statistics.mean(r["returned_count"] for r in rows), 1),
            "max_returned": max(r["returned_count"] for r in rows),
            "min_returned": min(r["returned_count"] for r in rows),
            "avg_size_kb": round(statistics.mean(r["output_size_bytes"] for r in rows) / 1024, 1),
            "avg_latency": round(statistics.mean(r["latency_seconds"] for r in rows), 2),
            "crashes": sum(1 for r in rows if "CRASH" in r["notes"]),
        }
        for tool, rows in by_tool.items()
    }


TOOL_ORDER = ["search_posts", "search_subreddit", "search_subreddits",
              "get_hot_posts", "get_top_posts", "get_rising_posts", "get_new_posts",
              "get_user_posts", "get_user_comments", "get_post_comments"]


def build_config_and_summary_lines(results: list[dict], agg: dict, now: str) -> list[str]:
    lines = [f"# API Payload Probe — {now}", "",
             "## Run Configuration", "",
             f"- Probe script: `dev/retrieval/01_payload_limits.py`",
             f"- Run-Date: {now}",
             f"- Queries ({len(QUERIES)}): {', '.join(repr(q) for q in QUERIES)}",
             f"- Subreddits ({len(SUBREDDITS)}): {', '.join(SUBREDDITS)}",
             f"- Users ({len(USERS)}): {', '.join(USERS)}",
             f"- Fixed posts: {POSTS}",
             f"- Total calls recorded: {len(results)}", "",
             "## Summary", "",
             "| Tool | Calls | Avg returned | Max | Min | Avg size (KB) | Avg latency (s) | Crashes |",
             "|---|---|---|---|---|---|---|---|"]
    for t in TOOL_ORDER:
        if t not in agg:
            continue
        a = agg[t]
        lines.append(f"| {t} | {a['calls']} | {a['avg_returned']} | {a['max_returned']}"
                     f" | {a['min_returned']} | {a['avg_size_kb']} | {a['avg_latency']} | {a['crashes']} |")
    return lines


def build_per_tool_detail_lines(results: list[dict]) -> list[str]:
    lines: list[str] = ["", "## Per-Tool Detail", ""]
    for t in TOOL_ORDER:
        rows = [r for r in results if r["tool"] == t]
        if not rows:
            continue
        lines += [f"### {t}", "",
                  "| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |",
                  "|---|---|---|---|---|---|---|"]
        for r in rows:
            note = r["notes"].replace("|", "\\|")[:100]
            lines.append(f"| {r['input_id']} | {r['requested_limit']} | {r['returned_count']}"
                         f" | {'✓' if r['effective_cap_hit'] else '✗'}"
                         f" | {r['output_size_bytes']} | {r['latency_seconds']} | {note} |")
        lines.append("")
    return lines


def build_verified_findings_lines(results: list[dict]) -> list[str]:
    rising = [r for r in results if r["tool"] == "get_rising_posts"]
    rising_max = max((r["returned_count"] for r in rising), default=0)
    sub_rows = [r for r in results if r["tool"] == "search_subreddits"]
    crash_rows = [r for r in sub_rows if "CRASH" in r["notes"]]
    delta_rows = [r for r in results if r["tool"] == "get_post_comments" and "post_total=" in r["notes"]]
    lines = ["## Verified Findings", "",
              "### 1. get_rising_posts — API hard cap at 25", "",
              f"All {len(rising)} calls `--limit 100`. Max returned: **{rising_max}**. "
              f"All ≤ 25: **{all(r['returned_count'] <= 25 for r in rising)}**.", "",
              "### 2. get_post_comments — MIN_SCORE=3 silent filter", "",
              "No `--min-score` CLI flag. `MIN_SCORE=3` hardcoded in `get_post_comments.py` — "
              "all calls silently drop comments with score < 3.", ""]
    if delta_rows:
        lines += ["| Post / variant | API total | returned | delta |", "|---|---|---|---|"]
        for r in delta_rows:
            m = re.search(r"post_total=(\d+); returned=(\d+)", r["notes"])
            if m:
                api_n, ret_n = int(m.group(1)), int(m.group(2))
                lines.append(f"| {r['input_id']} | {api_n} | {ret_n} | {api_n - ret_n} |")
        lines.append("")
    lines += ["### 3. search_subreddits — TypeError on null subscribers", "",
              f"Crashes: **{len(crash_rows)}/{len(sub_rows)}** queries. "
              "Root cause: `f\"{s.get('subscribers', 0):,}\"` in `format_subreddits()` — "
              "Reddit API returns `subscribers: null` for some subreddits; `.get()` default not applied "
              "when key is present with null value → `TypeError: unsupported format string ... NoneType`.", ""]
    if crash_rows:
        lines.append(f"Crashing inputs: {', '.join(r['input_id'] for r in crash_rows)}")
        lines.append("")
    return lines


def build_fanout_implications_lines(results: list[dict]) -> list[str]:
    feed_counts = [r["returned_count"] for r in results if r["tool"] in
                   ("get_hot_posts", "get_top_posts", "get_rising_posts", "get_new_posts")]
    search_counts = [r["returned_count"] for r in results if r["tool"] == "search_posts"]
    avg_feed = round(statistics.mean(feed_counts), 1) if feed_counts else 0
    avg_search = round(statistics.mean(search_counts), 1) if search_counts else 0
    return ["## Implikationen für Meta-Tool Fan-out", "",
              f"1. **Feed payload**: avg {avg_feed} posts/call. "
              f"5 subreddits × 4 listing tools ≈ {round(avg_feed * 20)} posts pre-dedup (rising capped at 25).",
              f"2. **Search payload**: avg {avg_search} posts per `search_posts --limit 100`.",
              "3. **Rising cap**: always ≤ 25 — do not budget for 100 in fan-out sizing.",
              "4. **search_subreddits blocked**: crashes on subset of queries — exclude or wrap before meta-tool.",
              "5. **Comment retrieval rate**: `num_comments` metadata overstates retrievable comments "
              "(MIN_SCORE=3 + depth=5 combined). Use probe returned_count as budget baseline.", ""]


# Generate and write the full markdown report
def write_report(results: list[dict], agg: dict, path: Path) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines: list[str] = []
    lines += build_config_and_summary_lines(results, agg, now)
    lines += build_per_tool_detail_lines(results)
    lines += build_verified_findings_lines(results)
    lines += build_fanout_implications_lines(results)

    path.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
