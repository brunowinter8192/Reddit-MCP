#!/usr/bin/env python3
# INFRASTRUCTURE
import itertools
import re
import statistics
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
CLI = str(PROJECT_ROOT / "cli.py")
# Worktree: .venv lives in main repo (3 levels above worktree root); fall back to sys.executable
_venv = PROJECT_ROOT / ".venv" / "bin" / "python"
if not _venv.exists():
    _venv = PROJECT_ROOT.parent.parent.parent / ".venv" / "bin" / "python"
VENV_PYTHON = str(_venv) if _venv.exists() else sys.executable
REPORT_DIR = Path(__file__).parent / "md"
TMP_DIR = Path("/tmp/api_limits_probe")

QUERIES = [
    "claude",
    "fastapi",
    "context window",
    "/btw",
    "machine learning",
    "rust async tokio",
    "tshirts socks",
]

SORT_MODES = ["relevance", "hot", "top", "new", "comments"]

LIMIT = 100


# ORCHESTRATOR

# Run full dedup probe matrix, aggregate, write report
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Probe start: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    results = probe_all_queries()
    agg = aggregate_results(results)
    report_path = REPORT_DIR / f"02_{datetime.now().strftime('%Y-%m-%d')}_search_dedup.md"
    write_report(results, agg, report_path)
    print(f"\nReport: {report_path}", flush=True)


# FUNCTIONS

# Execute one search_posts CLI call; write raw output to /tmp; sleep 1s rate cushion
def run_call(query: str, sort_mode: str) -> dict:
    cmd = [VENV_PYTHON, CLI, "search_posts", query,
           "--sort-by", sort_mode, "--limit", str(LIMIT)]
    t0 = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    latency = round(time.time() - t0, 2)
    q_id = re.sub(r"[^\w]", "_", query)[:20]
    tmp_path = TMP_DIR / f"02_{q_id}__{sort_mode}.txt"
    tmp_path.write_text(proc.stdout)
    time.sleep(1)
    return {
        "returncode": proc.returncode,
        "output": proc.stdout,
        "error": proc.stderr.strip(),
        "latency_seconds": latency,
    }


# Extract post IDs from CLI output using ID-line pattern
def parse_post_ids(output: str) -> list[str]:
    return re.findall(r"^ID: (\S+)", output, re.MULTILINE)


# Probe all 5 sort modes for one query; return 5 result dicts
def probe_one_query(query: str) -> list[dict]:
    print(f"  query={query!r}", flush=True)
    results = []
    for mode in SORT_MODES:
        call = run_call(query, mode)
        if call["returncode"] != 0:
            returned_count = 0
            post_ids: list[str] = []
            notes = f"CRASH: {call['error'][:120]}" if call["error"] else "non-zero exit"
        elif not call["output"].strip() or len(call["output"]) < 100:
            returned_count = 0
            post_ids = []
            notes = "no results"
        else:
            post_ids = parse_post_ids(call["output"])
            returned_count = len(post_ids)
            notes = ""
        results.append({
            "query": query,
            "sort_mode": mode,
            "requested_limit": LIMIT,
            "returned_count": returned_count,
            "latency_seconds": call["latency_seconds"],
            "post_ids": post_ids,
            "notes": notes,
        })
        print(f"    {mode}: {returned_count} posts ({call['latency_seconds']}s)"
              + (f" [{notes[:60]}]" if notes else ""), flush=True)
    return results


# Run probe for all 7 queries
def probe_all_queries() -> list[dict]:
    all_results = []
    for q in QUERIES:
        all_results.extend(probe_one_query(q))
    return all_results


# Per-query dedup stats: union, all-5 intersection, pairwise overlaps, exclusive contribution
def aggregate_per_query(results: list[dict]) -> dict:
    per_query: dict[str, dict] = {}
    for q in QUERIES:
        rows = [r for r in results if r["query"] == q]
        mode_sets: dict[str, set[str]] = {r["sort_mode"]: set(r["post_ids"]) for r in rows}
        all_sets = list(mode_sets.values())
        union_count = len(set().union(*all_sets)) if any(all_sets) else 0
        intersection_all_5 = (
            len(set.intersection(*[s for s in all_sets if s]))
            if sum(1 for s in all_sets if s) == 5 else 0
        )
        # 10 pairwise overlaps
        pair_overlaps: dict[tuple[str, str], int] = {}
        for a, b in itertools.combinations(SORT_MODES, 2):
            pair_overlaps[(a, b)] = len(mode_sets[a] & mode_sets[b])
        # Exclusive contribution per mode
        unique_per_mode: dict[str, int] = {}
        for m in SORT_MODES:
            others = set().union(*[s for k, s in mode_sets.items() if k != m])
            unique_per_mode[m] = len(mode_sets[m] - others)
        per_query[q] = {
            "mode_counts": {r["sort_mode"]: r["returned_count"] for r in rows},
            "union_count": union_count,
            "intersection_all_5": intersection_all_5,
            "pair_overlaps": pair_overlaps,
            "unique_per_mode": unique_per_mode,
            "total_requested": LIMIT * len(SORT_MODES),
        }
    return per_query


# Per-mode aggregates across queries (excluding total-0 queries from means)
def aggregate_per_mode(results: list[dict], per_query: dict) -> dict:
    per_mode: dict[str, dict] = {}
    for m in SORT_MODES:
        mode_rows = [r for r in results if r["sort_mode"] == m]
        returned_vals = [r["returned_count"] for r in mode_rows]
        unique_vals = [per_query[r["query"]]["unique_per_mode"][m] for r in mode_rows]
        nonzero_returned = [v for v in returned_vals if v > 0]
        calls_with_results = len(nonzero_returned)
        avg_returned = round(statistics.mean(returned_vals), 1) if returned_vals else 0
        avg_unique = round(statistics.mean(unique_vals), 1) if unique_vals else 0
        unique_yield_pct = (
            round(avg_unique / avg_returned * 100, 1) if avg_returned > 0 else 0.0
        )
        per_mode[m] = {
            "calls_returning": calls_with_results,
            "avg_returned": avg_returned,
            "avg_unique_to_mode": avg_unique,
            "unique_yield_pct": unique_yield_pct,
        }
    return per_mode


# Aggregate summary stats (avg/max/min union, zero-result queries)
def aggregate_summary(results: list[dict], per_query: dict) -> dict:
    union_vals = [per_query[q]["union_count"] for q in QUERIES]
    nonzero_unions = [(q, v) for q, v in zip(QUERIES, union_vals) if v > 0]
    zero_queries = [q for q, v in zip(QUERIES, union_vals) if v == 0]
    avg_union = round(statistics.mean([v for _, v in nonzero_unions]), 1) if nonzero_unions else 0
    max_q, max_v = max(nonzero_unions, key=lambda x: x[1]) if nonzero_unions else ("—", 0)
    min_q, min_v = min(nonzero_unions, key=lambda x: x[1]) if nonzero_unions else ("—", 0)

    return {
        "avg_union_excl_zero": avg_union,
        "max_union": max_v,
        "max_union_query": max_q,
        "min_union_excl_zero": min_v,
        "min_union_query": min_q,
        "zero_result_queries": zero_queries,
        "total_calls": len(results),
    }


# Compute per-query dedup stats and per-mode aggregates across queries
def aggregate_results(results: list[dict]) -> dict:
    per_query = aggregate_per_query(results)
    per_mode = aggregate_per_mode(results, per_query)
    summary = aggregate_summary(results, per_query)
    return {"per_query": per_query, "per_mode": per_mode, "summary": summary}


def build_config_lines(agg: dict, now: str) -> list[str]:
    sm = agg["summary"]
    pq = agg["per_query"]
    lines: list[str] = [
        f"# search_posts Cross-Mode Dedup Probe — {now}", "",
        "## Run Configuration", "",
        f"- Probe script: `dev/retrieval/02_search_dedup.py`",
        f"- Run-Date: {now}",
        f"- Queries ({len(QUERIES)}): {', '.join(repr(q) for q in QUERIES)}",
        f"- Sort modes ({len(SORT_MODES)}): {', '.join(SORT_MODES)}",
        f"- Limit per call: {LIMIT}",
        f"- Total calls: {sm['total_calls']}", "",
        "## Summary per Query", "",
        "| Query | rel | hot | top | new | comm | Union | All 5 | % of max 500 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for q in QUERIES:
        d = pq[q]
        mc = d["mode_counts"]
        pct = round(d["union_count"] / 500 * 100, 1)
        lines.append(
            f"| {q!r} | {mc.get('relevance',0)} | {mc.get('hot',0)} | {mc.get('top',0)}"
            f" | {mc.get('new',0)} | {mc.get('comments',0)}"
            f" | {d['union_count']} | {d['intersection_all_5']} | {pct}% |"
        )
    return lines


def build_overlap_lines(agg: dict) -> list[str]:
    pq = agg["per_query"]
    lines: list[str] = ["", "## Cross-Mode Overlap per Query", ""]
    for q in QUERIES:
        d = pq[q]
        lines += [f"### {q!r}", "",
                  "| Mode A | Mode B | Shared post IDs |",
                  "|---|---|---|"]
        for (a, b), count in d["pair_overlaps"].items():
            lines.append(f"| {a} | {b} | {count} |")
        lines += [
            "",
            f"Unique per mode: "
            + " | ".join(f"{m}={d['unique_per_mode'][m]}" for m in SORT_MODES),
            "",
        ]
    return lines


def build_mode_contribution_lines(agg: dict) -> list[str]:
    pm = agg["per_mode"]
    lines: list[str] = [
        "## Exclusive Contribution per Mode (aggregated across queries)", "",
        "| Sort mode | Calls returning >0 | Avg unique-to-this-mode | Avg returned | Unique yield % |",
        "|---|---|---|---|---|",
    ]
    for m in SORT_MODES:
        d = pm[m]
        lines.append(
            f"| {m} | {d['calls_returning']} | {d['avg_unique_to_mode']}"
            f" | {d['avg_returned']} | {d['unique_yield_pct']}% |"
        )
    return lines


def build_aggregate_lines(agg: dict) -> list[str]:
    pm = agg["per_mode"]
    sm = agg["summary"]
    zero_str = ", ".join(repr(q) for q in sm["zero_result_queries"]) or "none"
    lines: list[str] = [
        "", "## Aggregate", "",
        "| Metric | Value |",
        "|---|---|",
        f"| Avg union per query (excl. 0-result) | {sm['avg_union_excl_zero']} |",
        f"| Max union | {sm['max_union']} (query={sm['max_union_query']!r}) |",
        f"| Min union (excl. 0-result) | {sm['min_union_excl_zero']} (query={sm['min_union_query']!r}) |",
        f"| Queries with 0 results in all modes | {len(sm['zero_result_queries'])} ({zero_str}) |",
        "",
    ]

    # Fan-out implications — compute inline
    best_mode = max(SORT_MODES, key=lambda m: pm[m]["avg_unique_to_mode"])
    worst_mode = min(SORT_MODES, key=lambda m: pm[m]["avg_unique_to_mode"])
    avg_u = sm["avg_union_excl_zero"]
    dup_pct = round((500 - avg_u) / 500 * 100, 1) if avg_u else 0
    lines += [
        "## Implications für Meta-Tool Fan-out", "",
        f"1. **Avg unique yield per query**: {avg_u} posts after dedup across 5 sort modes "
        f"({dup_pct}% of theoretical 500 are duplicates).",
        f"2. **Mode with highest exclusive contribution**: `{best_mode}` "
        f"(avg {pm[best_mode]['avg_unique_to_mode']} posts found only in this mode).",
        f"3. **Mode with lowest exclusive contribution**: `{worst_mode}` "
        f"(avg {pm[worst_mode]['avg_unique_to_mode']} exclusively-unique posts — "
        "consider whether it adds enough signal to justify the call).",
        "4. **All-5 intersection**: posts appearing in all sort modes are the most stable/canonical — "
        "useful as high-confidence seed set for downstream ranking.",
        "5. **0-result queries**: any query returning 0 across all modes indicates API-level no-match; "
        "fan-out budget for those queries should fall back to subreddit-level feed tools.",
        "",
    ]
    return lines


# Generate and write the full markdown report
def write_report(results: list[dict], agg: dict, path: Path) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines: list[str] = []
    lines += build_config_lines(agg, now)
    lines += build_overlap_lines(agg)
    lines += build_mode_contribution_lines(agg)
    lines += build_aggregate_lines(agg)

    path.write_text("\n".join(lines))


if __name__ == "__main__":
    main()
