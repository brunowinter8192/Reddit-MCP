#!/usr/bin/env python3
# INFRASTRUCTURE
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

QUERIES_OBERBEGRIFF = [
    ("claude",           "agentic AI"),
    ("fastapi",          "python"),
    ("/btw",             "claude"),
    ("context window",   "LLM"),
    ("machine learning", "machine learning"),
    ("rust async tokio", "rust"),
    ("tshirts socks",    "fashion"),
]

REPORT_DIR = Path(__file__).parent / "02_probe_oberbegriff_top20_reports"
DESC_PREVIEW = 140
TOP_N = 20


# ORCHESTRATOR

# Run 7 calls, write report, print [DONE] summary
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    results = run_all_calls()
    report_path = REPORT_DIR / f"{run_ts.strftime('%Y-%m-%d')}_initial.md"
    write_report(results, run_ts, report_path)
    n_ok = sum(1 for r in results if r["http_status"] == 200)
    print(f"[DONE] {len(results)} calls | {n_ok} x HTTP 200 | report: {report_path}", flush=True)


# FUNCTIONS

# Run all 7 calls in QUERIES_OBERBEGRIFF order; sleep 1s between; log each
def run_all_calls() -> list[dict]:
    results = []
    total = len(QUERIES_OBERBEGRIFF)
    for i, (query_label, oberbegriff) in enumerate(QUERIES_OBERBEGRIFF, 1):
        r = call_search(query_label, oberbegriff)
        results.append(r)
        status_tag = (f"HTTP {r['http_status']}" if r["http_status"] != -1
                      else f"ERR: {(r['error'] or '')[:50]}")
        print(
            f"[CALL {i:02d}/{total}] {query_label!r} | oberbegriff={oberbegriff!r} | "
            f"n_returned={r['n_returned']} | top20_min_subs={r['top20_min_subs']} | "
            f"t={r['latency_s']:.2f}s | {status_tag}",
            flush=True,
        )
        time.sleep(1)
    return results


# Call /subreddits/search for one oberbegriff; return result dict with sorted top-20
def call_search(query_label: str, oberbegriff: str) -> dict:
    t0 = time.time()
    try:
        url = f"{API_BASE}/subreddits/search.json"
        params = {"q": oberbegriff, "limit": 100, "raw_json": 1}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        body = resp.json()
        items = parse_and_sort(body)
        top20 = items[:TOP_N]
        min_subs = top20[-1]["subscribers"] if top20 else None
        return {
            "query_label": query_label,
            "oberbegriff": oberbegriff,
            "http_status": resp.status_code,
            "latency_s": latency_s,
            "n_returned": len(items),
            "top20": top20,
            "top20_min_subs": min_subs,
            "error": None,
        }
    except Exception as exc:
        return {
            "query_label": query_label,
            "oberbegriff": oberbegriff,
            "http_status": -1,
            "latency_s": round(time.time() - t0, 2),
            "n_returned": 0,
            "top20": [],
            "top20_min_subs": None,
            "error": str(exc)[:200],
        }


# Parse response children into item dicts, sort by subscribers desc (None → 0)
def parse_and_sort(body: dict) -> list[dict]:
    children = body.get("data", {}).get("children", [])
    items = []
    for child in children:
        d = child.get("data", {})
        desc = (d.get("public_description") or d.get("description") or "").replace("\n", " ").strip()
        preview = (desc[:DESC_PREVIEW] + "...") if len(desc) > DESC_PREVIEW else desc
        items.append({
            "display_name": d.get("display_name", ""),
            "subscribers": d.get("subscribers"),   # may be None
            "description": preview,
            "nsfw": d.get("over18", False),
        })
    items.sort(key=lambda x: x["subscribers"] or 0, reverse=True)
    return items


# Write full markdown report to path
def write_report(results: list[dict], run_ts: datetime, path: Path) -> None:
    L: list[str] = [
        "# Subreddit Discovery — Oberbegriff Top-20 Probe",
        f"Run: {run_ts.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total calls: {len(results)}", "",
        "## Summary Table", "",
        "| Query | Oberbegriff | n_returned | http_status |",
        "|---|---|---|---|",
    ]
    for r in results:
        L.append(f"| {r['query_label']} | {r['oberbegriff']} | {r['n_returned']} | {r['http_status']} |")
    L += ["", "## Per-Query Detail", ""]

    for r in results:
        L += [f'### Query: "{r["query_label"]}" — Oberbegriff: "{r["oberbegriff"]}"', ""]
        if r["http_status"] != 200:
            err = r.get("error") or f"HTTP {r['http_status']}"
            L += [f"Error: {err}", ""]
            continue

        L += [f"n_returned: {r['n_returned']}",
              "After sort by subscribers desc, top 20:", "",
              "| Rank | r/<name> | Subscribers | NSFW | Description (≤140 chars) |",
              "|---|---|---|---|---|"]

        for i, item in enumerate(r["top20"], 1):
            if i == 11:
                L.append("| **— Top-10 cut above — Top-11–20 below —** | | | | |")
            subs = item["subscribers"] if item["subscribers"] is not None else "None"
            nsfw = "yes" if item["nsfw"] else "no"
            desc = (item["description"] or "").replace("|", "\\|")
            L.append(f"| {i} | r/{item['display_name']} | {subs} | {nsfw} | {desc} |")

        if len(r["top20"]) < TOP_N:
            L.append(f"_(only {len(r['top20'])} results returned — fewer than {TOP_N})_")
        L.append("")

    path.write_text("\n".join(L))


if __name__ == "__main__":
    main()
