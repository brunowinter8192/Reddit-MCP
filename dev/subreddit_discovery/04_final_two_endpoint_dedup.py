#!/usr/bin/env python3
# INFRASTRUCTURE
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

QUERIES_OBERBEGRIFF = [
    ("claude",           "claude"),            # literal — r/claude exists
    ("fastapi",          "fastapi"),           # literal — r/FastAPI exists
    ("/btw",             "claude"),            # broaden — no r/btw community
    ("context window",   "LLM"),              # broaden — no r/context_window community
    ("machine learning", "machine learning"),  # literal
    ("rust async tokio", "rust"),             # broaden — full phrase too narrow
    ("tshirts socks",    "fashion"),          # broaden — multi-concept query
]

REPORT_DIR = Path(__file__).parent / "04_final_two_endpoint_dedup_reports"
DESC_PREVIEW = 140
TOP_N = 10
EP_SEARCH       = "/subreddits/search"
EP_AUTOCOMPLETE = "/api/subreddit_autocomplete_v2"


# ORCHESTRATOR

# Run 14 API calls (7 queries × 2 endpoints), dedup-merge, write report
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    results = run_all_calls()
    report_path = REPORT_DIR / f"{run_ts.strftime('%Y-%m-%d')}_initial.md"
    write_report(results, run_ts, report_path)
    n_ok = sum(1 for r in results if r["topic_status"] == 200 and r["name_status"] == 200)
    print(f"[DONE] {2 * len(results)} calls | {2 * n_ok} x HTTP 200 | report: {report_path}", flush=True)


# FUNCTIONS

# Run all 14 calls sequentially, sleep 1s between each, log each call
def run_all_calls() -> list[dict]:
    results = []
    call_n = 0
    total = 2 * len(QUERIES_OBERBEGRIFF)
    for query_label, oberbegriff in QUERIES_OBERBEGRIFF:
        call_n += 1
        t_items, t_status, t_lat = fetch_endpoint(
            f"{API_BASE}/subreddits/search.json",
            {"q": oberbegriff, "limit": 100, "raw_json": 1},
        )
        print(f"[CALL {call_n:02d}/{total}] {query_label!r} | {EP_SEARCH} | "
              f"n={len(t_items)} | t={t_lat:.2f}s | HTTP {t_status}", flush=True)
        time.sleep(1)

        call_n += 1
        n_items, n_status, n_lat = fetch_endpoint(
            f"{API_BASE}/api/subreddit_autocomplete_v2.json",
            {"query": oberbegriff[:25], "limit": 10,
             "include_over_18": "true", "include_profiles": "false"},
        )
        print(f"[CALL {call_n:02d}/{total}] {query_label!r} | {EP_AUTOCOMPLETE} | "
              f"n={len(n_items)} | t={n_lat:.2f}s | HTTP {n_status}", flush=True)
        time.sleep(1)

        top_n, n_unique = dedup_merge(t_items, n_items)
        results.append({
            "query_label": query_label, "oberbegriff": oberbegriff,
            "topic_status": t_status, "name_status": n_status,
            "n_topic": len(t_items), "n_name": len(n_items),
            "n_unique_to_name": n_unique, "n_final": len(top_n),
            "top_n": top_n,
        })
    return results


# Fetch one endpoint; return (items, http_status, latency_s)
def fetch_endpoint(url: str, params: dict) -> tuple[list[dict], int, float]:
    t0 = time.time()
    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        return parse_children(resp.json()), resp.status_code, round(time.time() - t0, 2)
    except Exception:
        return [], -1, round(time.time() - t0, 2)


# Parse data.children into item dicts, preserving API-returned order
def parse_children(body: dict) -> list[dict]:
    items = []
    for child in body.get("data", {}).get("children", []):
        d = child.get("data", {})
        desc = (d.get("public_description") or d.get("description") or "").replace("\n", " ").strip()
        preview = (desc[:DESC_PREVIEW] + "...") if len(desc) > DESC_PREVIEW else desc
        items.append({
            "display_name": d.get("display_name", ""),
            "subscribers": d.get("subscribers"),   # may be None
            "description": preview,
            "nsfw": d.get("over18", False),
        })
    return items


# Dedup-merge topic (native order first) + name (append unique additions); return (top_n, n_unique_to_name)
def dedup_merge(topic_items: list[dict], name_items: list[dict]) -> tuple[list[dict], int]:
    topic_lower = {item["display_name"].lower() for item in topic_items}
    name_lower  = {item["display_name"].lower() for item in name_items}
    both_lower  = topic_lower & name_lower
    n_unique_to_name = len(name_lower - topic_lower)
    seen: set[str] = set()
    merged: list[dict] = []
    for item in topic_items:
        low = item["display_name"].lower()
        source = "both" if low in both_lower else "topic"
        merged.append({**item, "source": source})
        seen.add(low)
    for item in name_items:
        low = item["display_name"].lower()
        if low not in seen:
            merged.append({**item, "source": "name"})
            seen.add(low)
    return merged[:TOP_N], n_unique_to_name


# Write full markdown report to path
def write_report(results: list[dict], run_ts: datetime, path: Path) -> None:
    L: list[str] = [
        "# Final Two-Endpoint Dedup Top-10 Probe",
        f"Run: {run_ts.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total API calls: {2 * len(results)} (7 queries × 2 endpoints)", "",
        "## Summary Table", "",
        "| Query | Oberbegriff | n_topic | n_name | n_unique_to_name | n_final |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        L.append(f"| {r['query_label']} | {r['oberbegriff']} | {r['n_topic']} "
                 f"| {r['n_name']} | {r['n_unique_to_name']} | {r['n_final']} |")
    L += ["", "## Per-Query Output", ""]
    for r in results:
        L += [f'### Query: "{r["query_label"]}" — Oberbegriff: "{r["oberbegriff"]}"', "",
              "| Rank | r/<name> | Subscribers | NSFW | Source | Description (≤140 chars) |",
              "|---|---|---|---|---|---|"]
        for i, item in enumerate(r["top_n"], 1):
            subs = item["subscribers"] if item["subscribers"] is not None else "None"
            nsfw = "yes" if item["nsfw"] else "no"
            desc = (item["description"] or "").replace("|", "\\|")
            L.append(f"| {i} | r/{item['display_name']} | {subs} | {nsfw} | {item['source']} | {desc} |")
        L.append("")
    path.write_text("\n".join(L))


if __name__ == "__main__":
    main()
