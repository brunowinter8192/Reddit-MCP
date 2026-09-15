#!/usr/bin/env python3
# INFRASTRUCTURE
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

QUERIES = [
    ("claude",           ["claude"]),
    ("fastapi",          ["fastapi"]),
    ("/btw",             ["/btw"]),
    ("context window",   ["context window", "context", "window"]),
    ("machine learning", ["machine learning", "machine", "learning"]),
    ("rust async tokio", ["rust async tokio", "rust", "async", "tokio"]),
    ("tshirts socks",    ["tshirts socks", "tshirts", "socks"]),
]

REPORT_DIR = Path(__file__).parent / "md"

EP_SEARCH       = "/subreddits/search"
EP_NAMES        = "/api/search_reddit_names"
EP_AUTOCOMPLETE = "/api/subreddit_autocomplete_v2"
ENDPOINTS = [EP_SEARCH, EP_NAMES, EP_AUTOCOMPLETE]

DESC_PREVIEW = 120


# ORCHESTRATOR

# Run all 48 calls, write report, print [DONE] summary
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')}", flush=True)
    results = run_all_calls()
    report_path = REPORT_DIR / f"01_{run_ts.strftime('%Y-%m-%d')}_initial.md"
    write_report(results, run_ts, report_path)
    n_ok = sum(1 for r in results if r["http_status"] == 200)
    print(f"[DONE] {len(results)} calls | {n_ok} x HTTP 200 | report: {report_path}", flush=True)


# FUNCTIONS

# Run all 48 API calls in QUERIES × ENDPOINTS order; sleep 1s between; log each
def run_all_calls() -> list[dict]:
    results = []
    call_n = 0
    for query_label, search_strings in QUERIES:
        for search_string in search_strings:
            for endpoint in ENDPOINTS:
                call_n += 1
                r = call_endpoint(endpoint, search_string, query_label)
                results.append(r)
                status_tag = (f"HTTP {r['http_status']}" if r["http_status"] != -1
                              else f"ERR: {(r['error'] or '')[:50]}")
                print(
                    f"[CALL {call_n:02d}/48] {query_label!r} | {search_string!r} | "
                    f"{endpoint} | n={r['n_results']} | t={r['latency_s']:.2f}s | {status_tag}",
                    flush=True,
                )
                time.sleep(1)
    return results


# Call one endpoint for one search string; return result dict
def call_endpoint(endpoint: str, search_string: str, query_label: str) -> dict:
    t0 = time.time()
    try:
        if endpoint == EP_SEARCH:
            url = f"{API_BASE}/subreddits/search.json"
            params: dict = {"q": search_string, "limit": 100, "raw_json": 1}
        elif endpoint == EP_NAMES:
            url = f"{API_BASE}/api/search_reddit_names.json"
            params = {"query": search_string, "include_over_18": "true",
                      "include_unadvertisable": "true"}
        else:
            url = f"{API_BASE}/api/subreddit_autocomplete_v2.json"
            params = {"query": search_string, "limit": 10,
                      "include_over_18": "true", "include_profiles": "false"}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        body = resp.json()
        items = parse_items(endpoint, body)
        return {
            "query_label": query_label, "search_string": search_string,
            "endpoint": endpoint, "http_status": resp.status_code,
            "latency_s": latency_s, "body_size_b": len(resp.content),
            "n_results": len(items), "items": items, "error": None,
        }
    except Exception as exc:
        return {
            "query_label": query_label, "search_string": search_string,
            "endpoint": endpoint, "http_status": -1,
            "latency_s": round(time.time() - t0, 2), "body_size_b": 0,
            "n_results": 0, "items": [], "error": str(exc)[:200],
        }


# Parse API response body into list of item dicts based on endpoint type
def parse_items(endpoint: str, body: dict) -> list[dict]:
    if endpoint == EP_NAMES:
        return [{"display_name": n, "subscribers": "n/a", "description": "n/a", "nsfw": "n/a"}
                for n in body.get("names", [])]
    children = body.get("data", {}).get("children", [])
    items = []
    for child in children:
        d = child.get("data", {})
        desc = (d.get("public_description") or d.get("description") or "").replace("\n", " ").strip()
        preview = (desc[:DESC_PREVIEW] + "...") if len(desc) > DESC_PREVIEW else desc
        items.append({
            "display_name": d.get("display_name", ""),
            "subscribers": d.get("subscribers"),   # may be None — kept as-is, never crashes
            "description": preview,
            "nsfw": d.get("over18", False),
        })
    return items


def build_summary_table_lines(results: list[dict], run_ts: datetime) -> list[str]:
    L: list[str] = [
        "# Subreddit Discovery — Endpoint Comparison Probe",
        f"Run: {run_ts.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total calls: {len(results)}", "",
        "## Summary Table", "",
        "| Query | Search-String | Endpoint | n_results | latency_s | http_status |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        L.append(f"| {r['query_label']} | {r['search_string']} | {r['endpoint']}"
                 f" | {r['n_results']} | {r['latency_s']} | {r['http_status']} |")
    return L


# Render one endpoint's result block; adds newly-seen names to all_names
def build_endpoint_result_lines(ep_r: dict | None, endpoint: str, search_string: str, all_names: set[str]) -> list[str]:
    q_param = "q" if endpoint == EP_SEARCH else "query"
    L: list[str] = [f"##### Endpoint: {endpoint}?{q_param}={search_string}", ""]

    if ep_r is None or ep_r["http_status"] == -1:
        err = (ep_r or {}).get("error", "no result")
        L += [f"Error: {err}", ""]
        return L
    if ep_r["http_status"] != 200:
        L += [f"HTTP {ep_r['http_status']}", ""]
        return L
    if not ep_r["items"]:
        L += ["_(0 results)_", ""]
        return L

    if endpoint == EP_NAMES:
        L += ["| # | r/<name> |", "|---|---|"]
        for i, item in enumerate(ep_r["items"], 1):
            L.append(f"| {i} | r/{item['display_name']} |")
            all_names.add(item["display_name"])
        L += ["", "_Note: this endpoint returns names only — subscriber/description data not included._", ""]
    else:
        L += ["| # | r/<name> | subscribers | NSFW | description (≤120 chars) |",
              "|---|---|---|---|---|"]
        for i, item in enumerate(ep_r["items"], 1):
            subs = item["subscribers"] if item["subscribers"] is not None else "None"
            nsfw = "yes" if item["nsfw"] else "no"
            desc = (item["description"] or "").replace("|", "\\|")
            L.append(f"| {i} | r/{item['display_name']} | {subs} | {nsfw} | {desc} |")
            if item["display_name"]:
                all_names.add(item["display_name"])
        L.append("")
    return L


def build_search_string_lines(search_string: str, s_results: list[dict], all_names: set[str]) -> list[str]:
    L: list[str] = [f'#### Search-String: "{search_string}"', ""]
    for endpoint in ENDPOINTS:
        ep_r = next((r for r in s_results if r["endpoint"] == endpoint), None)
        L += build_endpoint_result_lines(ep_r, endpoint, search_string, all_names)
    return L


def build_query_detail_lines(query_label: str, search_strings: list[str], q_results: list[dict]) -> list[str]:
    all_names: set[str] = set()
    L: list[str] = [f'### Query: "{query_label}"', ""]

    for search_string in search_strings:
        s_results = [r for r in q_results if r["search_string"] == search_string]
        L += build_search_string_lines(search_string, s_results, all_names)

    L += [f'#### Union across all variants of query "{query_label}"', ""]
    if all_names:
        L.append("Sorted list of unique subreddit names found across all 3 endpoints × all search-strings for this query:")
        for name in sorted(all_names, key=str.lower):
            L.append(f"- r/{name}")
    else:
        L.append("_(no subreddits found across any endpoint or search-string)_")
    L.append("")
    return L


# Write full markdown report to path
def write_report(results: list[dict], run_ts: datetime, path: Path) -> None:
    L: list[str] = build_summary_table_lines(results, run_ts)
    L += ["", "## Per-Query Detail", ""]

    for query_label, search_strings in QUERIES:
        q_results = [r for r in results if r["query_label"] == query_label]
        L += build_query_detail_lines(query_label, search_strings, q_results)

    L += ["## Observations", ""]
    L.extend(build_observations(results))
    path.write_text("\n".join(L))


# Zero-result rate per endpoint (200-OK calls only)
def zero_result_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    for ep in ENDPOINTS:
        ep_rows = [r for r in results if r["endpoint"] == ep and r["http_status"] == 200]
        zero = [r["search_string"] for r in ep_rows if r["n_results"] == 0]
        if zero:
            obs.append(f"- `{ep}` returned 0 results for {len(zero)}/{len(ep_rows)} "
                       f"search-string(s): {', '.join(repr(s) for s in zero)}.")
    return obs


# Queries where all strings × all endpoints yield 0
def all_zero_query_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    for query_label, search_strings in QUERIES:
        q_rows = [r for r in results if r["query_label"] == query_label and r["http_status"] == 200]
        if q_rows and all(r["n_results"] == 0 for r in q_rows):
            obs.append(f"- Query `\"{query_label}\"` returned 0 across all endpoints and "
                       f"all search-strings ({', '.join(repr(s) for s in search_strings)}).")
    return obs


# Multi-word full-string vs term-splits
def multiword_split_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    for query_label, search_strings in QUERIES:
        if " " not in query_label or len(search_strings) == 1:
            continue
        full_total = sum(r["n_results"] for r in results
                         if r["query_label"] == query_label
                         and r["search_string"] == query_label
                         and r["http_status"] == 200)
        split_total = sum(r["n_results"] for r in results
                          if r["query_label"] == query_label
                          and r["search_string"] != query_label
                          and r["http_status"] == 200)
        if full_total == 0 and split_total > 0:
            obs.append(f"- Multi-word string `\"{query_label}\"` yielded 0; "
                       f"term-splits recovered {split_total} result(s) total.")
        elif full_total == 0 and split_total == 0:
            obs.append(f"- Multi-word string `\"{query_label}\"` and all its term-splits yielded 0.")
    return obs


# Name overlap between endpoint pairs for same search-string
def endpoint_overlap_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    all_strings = sorted({s for _, strings in QUERIES for s in strings})
    for s in all_strings:
        name_sets: dict[str, set[str]] = {}
        for ep in ENDPOINTS:
            ep_r = next((r for r in results if r["search_string"] == s and r["endpoint"] == ep), None)
            if ep_r and ep_r["n_results"] > 0:
                name_sets[ep] = {item["display_name"] for item in ep_r["items"]}
        for i, ep_a in enumerate(ENDPOINTS):
            for ep_b in ENDPOINTS[i + 1:]:
                if ep_a in name_sets and ep_b in name_sets:
                    overlap = name_sets[ep_a] & name_sets[ep_b]
                    if overlap:
                        sample = ", ".join(f"r/{n}" for n in sorted(overlap)[:3])
                        tail = "..." if len(overlap) > 3 else ""
                        obs.append(f"- For `\"{s}\"`, `{ep_a}` and `{ep_b}` share "
                                   f"{len(overlap)} name(s): {sample}{tail}.")
    return obs


# Non-200 HTTP responses and endpoint exceptions
def non_200_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    for r in results:
        if r["http_status"] not in (200, -1):
            obs.append(f"- `{r['endpoint']}` returned HTTP {r['http_status']} "
                       f"for search-string `\"{r['search_string']}\"`.")
    for r in results:
        if r["http_status"] == -1:
            obs.append(f"- `{r['endpoint']}` raised exception for `\"{r['search_string']}\"`"
                       f": {r['error']}")
    return obs


# Derive factual observations from results; return list of markdown bullet strings
def build_observations(results: list[dict]) -> list[str]:
    obs: list[str] = []
    obs += zero_result_observations(results)
    obs += all_zero_query_observations(results)
    obs += multiword_split_observations(results)
    obs += endpoint_overlap_observations(results)
    obs += non_200_observations(results)

    if not obs:
        obs.append("- All 48 calls returned HTTP 200 with results; review per-query tables above.")
    return obs


if __name__ == "__main__":
    main()
