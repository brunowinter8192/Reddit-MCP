#!/usr/bin/env python3
# INFRASTRUCTURE
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

# Source: dev/subreddit_discovery/picked_subs.md
PICKS = [
    ("claude",           ["ClaudeAI", "ClaudeCode", "Anthropic", "claude"]),
    ("fastapi",          ["FastAPI", "Python", "learnpython"]),
    ("/btw",             ["ClaudeCode", "ClaudeAI", "Anthropic"]),
    ("context window",   ["LLM", "LocalLLaMA", "LLMDevs", "MachineLearning"]),
    ("machine learning", ["MachineLearning", "learnmachinelearning", "MLQuestions", "deeplearning"]),
    ("rust async tokio", ["rust", "learnrust", "rust_gamedev"]),
    ("tshirts socks",    ["streetwear", "malefashionadvice", "femalefashionadvice", "fashion"]),
]

REPORT_DIR  = Path(__file__).parent / "05_probe_content_search_reports"
BODY_PREVIEW = 200
TOP_N_SCORE  = 10
TOTAL_CALLS  = sum(len(subs) for _, subs in PICKS)


# ORCHESTRATOR

# Run all 25 calls, dedup posts per query, write report, print [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')} | {TOTAL_CALLS} calls planned", flush=True)
    query_results = run_all_queries()
    report_path = REPORT_DIR / f"{run_ts.strftime('%Y-%m-%d')}_initial.md"
    write_report(query_results, run_ts, report_path)
    n_ok = sum(s["http_status"] == 200 for qr in query_results for s in qr["sub_stats"])
    print(f"[DONE] {TOTAL_CALLS} calls | {n_ok} x HTTP 200 | report: {report_path}", flush=True)


# FUNCTIONS

# Run all queries sequentially; return list of per-query result dicts
def run_all_queries() -> list[dict]:
    call_n = 0
    results = []
    for query_label, subs in PICKS:
        seen_ids: set[str] = {}
        unique_posts: dict[str, dict] = {}
        sub_stats: list[dict] = []
        seen_ids = set()

        for sub in subs:
            call_n += 1
            posts, status, latency = fetch_sub_search(sub, query_label)
            contribution = 0
            for post in posts:
                pid = post["id"]
                if pid not in seen_ids:
                    seen_ids.add(pid)
                    unique_posts[pid] = post
                    contribution += 1
            sub_stats.append({"sub": sub, "raw": len(posts),
                               "unique_contribution": contribution, "http_status": status})
            print(
                f"[CALL {call_n:02d}/{TOTAL_CALLS}] q={query_label!r} | r/{sub} | "
                f"raw={len(posts)} | contribution={contribution} | HTTP {status} | t={latency:.2f}s",
                flush=True,
            )
            time.sleep(1)

        all_unique = list(unique_posts.values())
        top10 = sorted(all_unique, key=lambda p: p["score"], reverse=True)[:TOP_N_SCORE]
        results.append({
            "query_label": query_label,
            "subs": subs,
            "sub_stats": sub_stats,
            "n_unique": len(all_unique),
            "n_total_raw": sum(s["raw"] for s in sub_stats),
            "top10": top10,
        })
    return results


# Fetch /r/<sub>/search for one query; return (posts, http_status, latency_s)
def fetch_sub_search(sub: str, query: str) -> tuple[list[dict], int, float]:
    t0 = time.time()
    try:
        url = f"{API_BASE}/r/{sub}/search.json"
        params = {"q": query, "sort": "relevance", "t": "all",
                  "limit": 100, "restrict_sr": "true", "type": "link", "raw_json": 1}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        posts = parse_posts(resp.json())
        return posts, resp.status_code, latency_s
    except Exception:
        return [], -1, round(time.time() - t0, 2)


# Parse data.children into post dicts
def parse_posts(body: dict) -> list[dict]:
    posts = []
    for child in body.get("data", {}).get("children", []):
        d = child.get("data", {})
        selftext = d.get("selftext", "") or ""
        if selftext in ("[removed]", "[deleted]"):
            selftext = ""
        preview = selftext.replace("\n", " ").strip()
        preview = (preview[:BODY_PREVIEW] + "...") if len(preview) > BODY_PREVIEW else preview
        posts.append({
            "id":           d.get("id", ""),
            "title":        d.get("title", ""),
            "score":        d.get("score") or 0,
            "num_comments": d.get("num_comments") or 0,
            "body_preview": preview,
            "permalink":    d.get("permalink", ""),
            "subreddit":    d.get("subreddit", ""),
        })
    return posts


# Write full markdown report to path
def write_report(query_results: list[dict], run_ts: datetime, path: Path) -> None:
    L: list[str] = [
        "# Content Search Inside Picked Subs — Probe 5",
        f"Run: {run_ts.strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total API calls: {TOTAL_CALLS}", "",
        "## Summary Table", "",
        "| Query | Subs queried | Total raw posts | Unique posts after dedup | Dedup ratio |",
        "|---|---|---|---|---|",
    ]
    for qr in query_results:
        ratio = (f"{qr['n_unique'] / qr['n_total_raw']:.2f}"
                 if qr["n_total_raw"] > 0 else "—")
        L.append(f"| {qr['query_label']} | {len(qr['subs'])} | {qr['n_total_raw']}"
                 f" | {qr['n_unique']} | {ratio} |")
    L += ["", "## Per-Query Detail", ""]

    for qr in query_results:
        sub_labels = ", ".join(f"r/{s}" for s in qr["subs"])
        L += [f'### Query: "{qr["query_label"]}"', "",
              f"Subs queried ({len(qr['subs'])}): {sub_labels}", "",
              "| Sub | Raw posts returned | Unique contribution (after dedup with earlier subs in list) |",
              "|---|---|---|"]
        for s in qr["sub_stats"]:
            status_note = f" (HTTP {s['http_status']})" if s["http_status"] != 200 else ""
            L.append(f"| r/{s['sub']} | {s['raw']}{status_note} | {s['unique_contribution']} |")
        L += ["", f"Total unique posts: {qr['n_unique']}", ""]

        L += [f"#### Top {TOP_N_SCORE} by score (across all subs)", "",
              "| Rank | Score | Comments | Sub | Title | Body preview |",
              "|---|---|---|---|---|---|"]
        for i, post in enumerate(qr["top10"], 1):
            title = post["title"].replace("|", "\\|")[:100]
            body  = post["body_preview"].replace("|", "\\|")[:120] if post["body_preview"] else "—"
            L.append(f"| {i} | {post['score']} | {post['num_comments']}"
                     f" | r/{post['subreddit']} | {title} | {body} |")
        L.append("")

    L += ["## Observations", ""]
    L.extend(build_observations(query_results))
    path.write_text("\n".join(L))


# Derive factual observations from query_results; return list of markdown bullets
def build_observations(query_results: list[dict]) -> list[str]:
    obs: list[str] = []

    unique_counts = [qr["n_unique"] for qr in query_results]
    obs.append(f"- Per-query unique-post counts range from {min(unique_counts)} "
               f"to {max(unique_counts)} (across the 7 queries).")

    for qr in query_results:
        zero_subs = [s["sub"] for s in qr["sub_stats"] if s["raw"] == 0]
        if zero_subs:
            obs.append(f"- Query `\"{qr['query_label']}\"`: r/{', r/'.join(zero_subs)} "
                       f"returned 0 posts (sub may not index this query term under restrict_sr).")

    for qr in query_results:
        cap_subs = [s["sub"] for s in qr["sub_stats"] if s["raw"] == 100]
        if cap_subs:
            obs.append(f"- Query `\"{qr['query_label']}\"`: r/{', r/'.join(cap_subs)} "
                       f"hit the 100-post cap — more posts likely exist beyond the limit.")

    for qr in query_results:
        total = qr["n_total_raw"]
        unique = qr["n_unique"]
        if total > 0 and unique < total * 0.8:
            overlap = total - unique
            obs.append(f"- Query `\"{qr['query_label']}\"`: {overlap} duplicate posts "
                       f"removed across subs ({unique}/{total} unique, "
                       f"{100*unique//total}% dedup ratio).")

    for qr in query_results:
        if qr["top10"]:
            top_score = qr["top10"][0]["score"]
            obs.append(f"- Query `\"{qr['query_label']}\"`: top post score = {top_score} "
                       f"(r/{qr['top10'][0]['subreddit']}).")

    errors = [(qr["query_label"], s["sub"], s["http_status"])
              for qr in query_results for s in qr["sub_stats"] if s["http_status"] != 200]
    for ql, sub, status in errors:
        obs.append(f"- `\"{ql}\"` / r/{sub}: HTTP {status} — sub may be private or quarantined.")

    if not obs:
        obs.append("- All 25 calls returned HTTP 200; review per-query tables above.")
    return obs


if __name__ == "__main__":
    main()
