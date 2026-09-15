#!/usr/bin/env python3
# INFRASTRUCTURE
import time
from datetime import datetime
from pathlib import Path

import requests

BLAND_UA   = "MCP-Reddit/1.0 (Read-Only)"
BROWSER_UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
               "AppleWebKit/537.36 (KHTML, like Gecko) "
               "Chrome/120.0.0.0 Safari/537.36")
HEADERS    = {"User-Agent": BLAND_UA}
API_BASE   = "https://www.reddit.com"

# 4 anomaly cases — sub × query pairs that returned 0 in Probe 5
ANOMALY_CASES = [
    {"id": 1, "sub": "ClaudeAI",       "query": "/btw",             "v5_query": "btw"},
    {"id": 2, "sub": "MachineLearning", "query": "context window",   "v5_query": '"context window"'},
    {"id": 3, "sub": "learnrust",      "query": "rust async tokio", "v5_query": "tokio"},
    {"id": 4, "sub": "fashion",        "query": "tshirts socks",    "v5_query": "tshirts"},
]

# Control case — V1 only; should return many results
CONTROL_CASE = {"id": 5, "sub": "ClaudeAI", "query": "claude"}

VARIANTS = ["V1", "V2", "V3", "V4", "V5", "V6", "V7"]
TOTAL_CALLS = len(ANOMALY_CASES) * len(VARIANTS) + 1   # 28 anomaly + 1 control

REPORT_DIR = Path(__file__).parent / "md"


# ORCHESTRATOR

# Run 29 API calls (4 cases × 7 variants + 1 control), write report, print [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')} | {TOTAL_CALLS} calls planned", flush=True)

    anomaly_results, control_result = run_all_calls()

    report_path = REPORT_DIR / f"06_{run_ts.strftime('%Y-%m-%d')}_initial.md"
    write_report(anomaly_results, control_result, run_ts, report_path)

    n_ok = (sum(r["http_status"] == 200 for case in anomaly_results for r in case["variants"])
            + (1 if control_result["http_status"] == 200 else 0))
    print(f"[DONE] {TOTAL_CALLS} calls | {n_ok} x HTTP 200 | report: {report_path}", flush=True)


# FUNCTIONS

# Run all anomaly variants then control; return (anomaly_results, control_result)
def run_all_calls() -> tuple[list[dict], dict]:
    call_n = 0
    anomaly_results = []

    for case in ANOMALY_CASES:
        variant_results = []
        for vid in VARIANTS:
            call_n += 1
            query, params, ua = build_variant(case, vid)
            posts, status, latency = fetch_sub_search(case["sub"], query, params, ua)
            top3 = [p["title"] for p in posts[:3]]
            variant_results.append({
                "variant": vid, "query": query, "http_status": status,
                "raw_count": len(posts), "top3_titles": top3, "latency_s": latency,
            })
            print(
                f"[CALL {call_n:02d}/{TOTAL_CALLS}] case={case['id']} {vid} | "
                f"r/{case['sub']} | q={query!r} | count={len(posts)} | "
                f"HTTP {status} | t={latency:.2f}s",
                flush=True,
            )
            time.sleep(1)
        anomaly_results.append({**case, "variants": variant_results})

    # Control: V1 only
    call_n += 1
    ctrl_query, ctrl_params, ctrl_ua = build_variant(CONTROL_CASE, "V1")
    ctrl_posts, ctrl_status, ctrl_latency = fetch_sub_search(
        CONTROL_CASE["sub"], ctrl_query, ctrl_params, ctrl_ua
    )
    control_result = {
        "sub": CONTROL_CASE["sub"], "query": ctrl_query,
        "http_status": ctrl_status, "raw_count": len(ctrl_posts),
        "top3_titles": [p["title"] for p in ctrl_posts[:3]], "latency_s": ctrl_latency,
    }
    print(
        f"[CALL {call_n:02d}/{TOTAL_CALLS}] case=5 V1 (control) | "
        f"r/{CONTROL_CASE['sub']} | q={ctrl_query!r} | count={len(ctrl_posts)} | "
        f"HTTP {ctrl_status} | t={ctrl_latency:.2f}s",
        flush=True,
    )
    time.sleep(1)

    return anomaly_results, control_result


# Build (query_string, params_dict, user_agent) for a given case and variant ID
def build_variant(case: dict, vid: str) -> tuple[str, dict, str]:
    base_query = case.get("query", "")
    v5_query   = case.get("v5_query", base_query)

    base_params = {
        "q": base_query, "sort": "relevance", "t": "all",
        "limit": 100, "restrict_sr": "true", "type": "link", "raw_json": 1,
    }

    if vid == "V1":
        return base_query, base_params, BLAND_UA
    if vid == "V2":
        p = {k: v for k, v in base_params.items() if k != "type"}
        return base_query, p, BLAND_UA
    if vid == "V3":
        p = {k: v for k, v in base_params.items() if k != "restrict_sr"}
        return base_query, p, BLAND_UA
    if vid == "V4":
        p = {k: v for k, v in base_params.items() if k not in ("type", "restrict_sr")}
        return base_query, p, BLAND_UA
    if vid == "V5":
        p = {**base_params, "q": v5_query}
        return v5_query, p, BLAND_UA
    if vid == "V6":
        return base_query, base_params, BROWSER_UA
    if vid == "V7":
        p = {k: v for k, v in base_params.items() if k not in ("type", "restrict_sr")}
        return base_query, p, BROWSER_UA

    raise ValueError(f"Unknown variant: {vid}")


# Fetch /r/<sub>/search.json with given params and UA; return (posts, http_status, latency_s)
def fetch_sub_search(sub: str, query: str, params: dict, ua: str) -> tuple[list[dict], int, float]:
    t0 = time.time()
    try:
        url = f"{API_BASE}/r/{sub}/search.json"
        headers = {"User-Agent": ua}
        resp = requests.get(url, headers=headers, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        posts = parse_posts(resp.json())
        return posts, resp.status_code, latency_s
    except Exception:
        return [], -1, round(time.time() - t0, 2)


# Parse data.children into post dicts (title only needed for top-3 display)
def parse_posts(body: dict) -> list[dict]:
    posts = []
    for child in body.get("data", {}).get("children", []):
        d = child.get("data", {})
        posts.append({
            "id":    d.get("id", ""),
            "title": d.get("title", ""),
            "score": d.get("score") or 0,
        })
    return posts


# Section 1 — Summary table
def build_summary_table_lines(anomaly_results: list[dict], control_result: dict) -> list[str]:
    L: list[str] = [
        "## Summary Table",
        "",
        "Rows: anomaly cases. Columns: V1–V7 raw post count. Control (case 5) in separate row.",
        "",
        "| Case | Sub | Query | V1 | V2 | V3 | V4 | V5 | V6 | V7 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for case in anomaly_results:
        counts = {r["variant"]: r["raw_count"] for r in case["variants"]}
        row_cells = " | ".join(str(counts.get(v, "—")) for v in VARIANTS)
        L.append(f"| {case['id']} | r/{case['sub']} | `{case['query']}` | {row_cells} |")
    ctrl = control_result
    L.append(f"| 5 (ctrl) | r/{ctrl['sub']} | `{ctrl['query']}` (V1 only) | "
             f"{ctrl['raw_count']} | — | — | — | — | — | — |")
    L.append("")
    return L


# Section 2 — Per-case detail tables
def build_per_case_detail_lines(anomaly_results: list[dict], control_result: dict) -> list[str]:
    L: list[str] = ["## Per-Case Detail", ""]
    for case in anomaly_results:
        L += [
            f"### Case {case['id']}: r/{case['sub']} × `{case['query']}`",
            "",
            "| Variant | Query sent | HTTP | Count | Top-3 titles |",
            "|---|---|---|---|---|",
        ]
        for r in case["variants"]:
            top3_str = " / ".join(f'"{t[:60]}"' for t in r["top3_titles"]) if r["top3_titles"] else "—"
            top3_str = top3_str.replace("|", "\\|")
            L.append(
                f"| {r['variant']} | `{r['query']}` | {r['http_status']} "
                f"| {r['raw_count']} | {top3_str} |"
            )
        L.append("")

    # Control case detail
    ctrl = control_result
    L += [
        f"### Case 5 (control): r/{ctrl['sub']} × `{ctrl['query']}` — V1 only",
        "",
        "| Variant | HTTP | Count | Top-3 titles |",
        "|---|---|---|---|",
    ]
    top3_str = " / ".join(f'"{t[:60]}"' for t in ctrl["top3_titles"]) if ctrl["top3_titles"] else "—"
    top3_str = top3_str.replace("|", "\\|")
    L.append(f"| V1 | {ctrl['http_status']} | {ctrl['raw_count']} | {top3_str} |")
    L.append("")
    return L


# Write full markdown report to path
def write_report(anomaly_results: list[dict], control_result: dict,
                 run_ts: datetime, path: Path) -> None:
    L: list[str] = [
        "# API Anomaly Variant Matrix — Probe 6",
        f"Run: {run_ts.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total API calls: {TOTAL_CALLS} (4 anomaly cases × 7 variants + 1 control)", "",
    ]

    L += build_summary_table_lines(anomaly_results, control_result)
    L += build_per_case_detail_lines(anomaly_results, control_result)

    # Section 3 — Conclusion
    L += ["## Conclusion", ""]
    L.extend(build_conclusion(anomaly_results))

    path.write_text("\n".join(L))


# Separate transient (V1 recovers) from persistent (V1 still 0)
def classify_cases(anomaly_results: list[dict]) -> tuple[list[dict], list[dict]]:
    transient: list[dict] = []
    persistent: list[dict] = []
    for case in anomaly_results:
        v1_count = next(r["raw_count"] for r in case["variants"] if r["variant"] == "V1")
        (transient if v1_count > 0 else persistent).append(case)
    return transient, persistent


def build_transient_lines(transient: list[dict]) -> list[str]:
    if not transient:
        return []
    labels = ", ".join(
        f"Case {c['id']} (`r/{c['sub']}` × `{c['query']}`)" for c in transient
    )
    return [
        f"**Transient anomalies (V1 baseline now returns >0):** {labels}",
        "",
        "These cases were not reproducible with the same Probe-5 baseline params.",
        "The Probe-5 0-results were Reddit search-index state or time-of-day variation.",
        "No specific param or UA is implicated — no production fix needed for these cases.",
        "",
    ]


def build_persistent_classification_lines(persistent: list[dict]) -> list[str]:
    if not persistent:
        return []
    lines: list[str] = ["**Persistent anomalies (V1 still returns 0):**", ""]
    for case in persistent:
        vm = {r["variant"]: r for r in case["variants"]}
        v2 = vm["V2"]["raw_count"]
        v3 = vm["V3"]["raw_count"]
        v5 = vm["V5"]["raw_count"]
        v6 = vm["V6"]["raw_count"]
        lines.append(f"**Case {case['id']}: `r/{case['sub']}` × `{case['query']}`**")
        lines.append("")
        if v2 == 0 and v3 > 0:
            lines += [
                f"- `restrict_sr=true` is the cause: V2 (drop `type=link`, keep `restrict_sr`) → {v2}; "
                f"V3 (drop `restrict_sr`) → {v3}.",
                f"- UA is not the cause: V6 (browser UA + full params) → {v6}.",
                f"- Query mutation V5 (`{vm['V5']['query']}`) also recovers {v5} posts within "
                f"`restrict_sr=true` scope — genuine sub-scoped fix.",
                "- **Caveat:** V3/V4/V7 'recovery' drops `restrict_sr` → Reddit-wide search. "
                "Not a valid production fix.",
            ]
        elif v2 > 0 and v3 == 0:
            lines.append(f"- `type=link` is the cause: V2 → {v2}; V3 → {v3}.")
        elif v5 > 0:
            lines.append(f"- Query form causes the issue: V5 mutation (`{vm['V5']['query']}`) "
                         f"recovers {v5} posts; param-drop variants still fail.")
        elif v6 > 0:
            lines.append(f"- Browser UA is the cause: V6 → {v6}.")
        else:
            lines.append("- No single-param change resolves the issue — see next-steps below.")
        lines.append("")
    return lines


def build_no_recovery_lines() -> list[str]:
    return [
        "**No variant recovered posts for any anomaly case.**",
        "",
        "Candidates for next investigation:",
        "- GraphQL / shreddit API (different indexing path)",
        "- OAuth-authenticated calls (logged-in user vs. anonymous)",
        "- Subreddit mod-controlled search opt-out",
        "",
    ]


def build_conclusion_statement_lines(persistent: list[dict]) -> list[str]:
    lines: list[str] = []
    if not persistent:
        lines.append(
            "All 4 anomaly cases were transient — no persistent API anomaly confirmed. "
            "Probe-5 0-results were Reddit index state variation. No production change required."
        )
        return lines

    for case in persistent:
        vm = {r["variant"]: r for r in case["variants"]}
        v2 = vm["V2"]["raw_count"]
        v3 = vm["V3"]["raw_count"]
        v5 = vm["V5"]["raw_count"]
        v6 = vm["V6"]["raw_count"]
        v5_sample = vm["V5"]["top3_titles"][0][:80] if vm["V5"]["top3_titles"] else ""
        if v2 == 0 and v3 > 0:
            lines += [
                f"`restrict_sr=true` combined with multi-word query `{case['query']}` causes 0 results "
                f"in `r/{case['sub']}`. Evidence: V2 (drop `type=link`, keep `restrict_sr`) → {v2}; "
                f"V3 (drop `restrict_sr`) → {v3}; V6 (browser UA + full params) → {v6}. "
                "`type=link` and UA are not causal.",
                "",
                f"Production fix: **query normalization** — if `restrict_sr=true` + multi-word query "
                f"returns 0, retry with dominant single term. V5 confirms: single-term "
                f"`{vm['V5']['query']}` returns {v5} posts "
                + (f"(sample: \"{v5_sample}\")." if v5_sample else "."),
                "",
                "Do NOT drop `restrict_sr` as fallback — it converts the call to Reddit-wide search, "
                "defeating sub-scoped content retrieval.",
            ]
        else:
            lines.append(f"Case {case['id']}: cause not isolatable by single-param drop — "
                         "see classification section above.")
    return lines


# Unresolved persistent cases (no variant worked at all)
def build_unresolved_lines(persistent: list[dict]) -> list[str]:
    no_recovery = [c for c in persistent if all(r["raw_count"] == 0 for r in c["variants"])]
    if not no_recovery:
        return []
    case_labels = ", ".join(f"Case {c['id']} (r/{c['sub']})" for c in no_recovery)
    return [
        "",
        f"**No recovery for:** {case_labels}. Next investigation steps:",
        "- GraphQL / shreddit API (different search index)",
        "- OAuth-authenticated calls (logged-in user context)",
        "- Subreddit search-settings inspection (mod-controlled opt-out)",
    ]


# Derive cause conclusion from variant results; return list of markdown lines
def build_conclusion(anomaly_results: list[dict]) -> list[str]:
    transient, persistent = classify_cases(anomaly_results)

    lines: list[str] = ["### Case Classification", ""]
    lines += build_transient_lines(transient)
    lines += build_persistent_classification_lines(persistent)

    if not persistent and not transient:
        return lines + build_no_recovery_lines()

    lines += ["### Conclusion Statement", ""]
    lines += build_conclusion_statement_lines(persistent)
    lines += build_unresolved_lines(persistent)

    lines.append("")
    return lines


if __name__ == "__main__":
    main()
