#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

# Mirrors dev/subreddit_discovery/picked_subs.md
PICKS = [
    ("claude",           ["ClaudeAI", "ClaudeCode", "Anthropic", "claude"]),
    ("fastapi",          ["FastAPI", "Python", "learnpython"]),
    ("/btw",             ["ClaudeCode", "ClaudeAI", "Anthropic"]),
    ("context window",   ["LLM", "LocalLLaMA", "LLMDevs", "MachineLearning"]),
    ("machine learning", ["MachineLearning", "learnmachinelearning", "MLQuestions", "deeplearning"]),
    ("rust async tokio", ["rust", "learnrust", "rust_gamedev"]),
    ("tshirts socks",    ["streetwear", "malefashionadvice", "femalefashionadvice", "fashion"]),
]

REPORT_DIR  = Path(__file__).parent / "07_pool_dump_for_eyeball_reports"
TOTAL_CALLS = sum(len(subs) for _, subs in PICKS)  # 25


# ORCHESTRATOR

# Run 25 calls, build per-query post pools, write 7 MD reports, print summary + [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')} | {TOTAL_CALLS} calls planned", flush=True)

    query_results = run_all_queries(run_ts)

    for qr in query_results:
        write_query_report(qr, run_ts)

    print_summary(query_results)

    n_ok = sum(s["http_status"] == 200 for qr in query_results for s in qr["sub_stats"])
    print(f"[DONE] {TOTAL_CALLS} calls | {n_ok} x HTTP 200 | reports: {REPORT_DIR}", flush=True)


# FUNCTIONS

# Run all 25 calls sequentially; dedup posts per query; return list of per-query result dicts
def run_all_queries(run_ts: datetime) -> list[dict]:
    call_n = 0
    results = []
    for query_label, subs in PICKS:
        seen_ids: set[str] = set()
        pool: list[dict] = []
        sub_stats: list[dict] = []

        for sub in subs:
            call_n += 1
            posts, status, latency = fetch_sub_search(sub, query_label)
            contribution = 0
            for post in posts:
                if post["id"] not in seen_ids:
                    seen_ids.add(post["id"])
                    pool.append(post)
                    contribution += 1
            sub_stats.append({
                "sub": sub, "raw": len(posts),
                "contribution": contribution, "http_status": status,
            })
            print(
                f"[CALL {call_n:02d}/{TOTAL_CALLS}] q={query_label!r} | r/{sub} | "
                f"raw={len(posts)} | contribution={contribution} | HTTP {status} | t={latency:.2f}s",
                flush=True,
            )
            time.sleep(1)

        pool_sorted = sorted(pool, key=lambda p: p["score"], reverse=True)
        n_raw = sum(s["raw"] for s in sub_stats)
        results.append({
            "query_label": query_label,
            "subs": subs,
            "sub_stats": sub_stats,
            "pool": pool_sorted,
            "n_pool": len(pool_sorted),
            "n_raw": n_raw,
            "slug": query_slug(query_label),
        })
    return results


# Fetch /r/<sub>/search.json with V1 baseline params; return (posts, http_status, latency_s)
def fetch_sub_search(sub: str, query: str) -> tuple[list[dict], int, float]:
    t0 = time.time()
    try:
        url = f"{API_BASE}/r/{sub}/search.json"
        params = {"q": query, "sort": "relevance", "t": "all",
                  "limit": 100, "restrict_sr": "true", "type": "link", "raw_json": 1}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        return parse_posts(resp.json()), resp.status_code, latency_s
    except Exception:
        return [], -1, round(time.time() - t0, 2)


# Parse data.children into post dicts; compute age_days from created_utc; full selftext
def parse_posts(body: dict) -> list[dict]:
    now_ts = datetime.now().timestamp()
    posts = []
    for child in body.get("data", {}).get("children", []):
        d = child.get("data", {})
        selftext = d.get("selftext", "") or ""
        if selftext in ("[removed]", "[deleted]"):
            selftext = ""
        created = d.get("created_utc") or 0
        age_days = round((now_ts - created) / 86400) if created else 0
        posts.append({
            "id":           d.get("id", ""),
            "title":        d.get("title", ""),
            "subreddit":    d.get("subreddit", ""),
            "score":        d.get("score") or 0,
            "num_comments": d.get("num_comments") or 0,
            "upvote_ratio": d.get("upvote_ratio"),
            "age_days":     age_days,
            "selftext":     selftext,
            "permalink":    d.get("permalink", ""),
        })
    return posts


# Write one MD report for a single query's full post pool (per-post block format)
def write_query_report(qr: dict, run_ts: datetime) -> None:
    date_str = run_ts.strftime("%Y-%m-%d")
    path = REPORT_DIR / f"{qr['slug']}_{date_str}.md"

    n_raw  = qr["n_raw"]
    n_pool = qr["n_pool"]
    dedup_ratio = f"{n_pool / n_raw:.2f}" if n_raw > 0 else "—"
    sub_labels  = ", ".join(f"r/{s}" for s in qr["subs"])

    L: list[str] = [
        f'# Pool Dump: "{qr["query_label"]}" — {date_str}',
        "",
        f"Query: `{qr['query_label']}`",
        f"Subs queried: {sub_labels}",
        f"Pool size: {n_pool} posts (after dedup)",
        f"Dedup ratio: {dedup_ratio}",
        "",
        "## Per-Sub Contribution",
        "",
        "| Sub | Raw | Contribution |",
        "|---|---|---|",
    ]
    for s in qr["sub_stats"]:
        status_note = f" (HTTP {s['http_status']})" if s["http_status"] != 200 else ""
        L.append(f"| r/{s['sub']} | {s['raw']}{status_note} | {s['contribution']} |")

    L += ["", "## Full Pool (sorted by score desc)", ""]

    for i, post in enumerate(qr["pool"], 1):
        link  = f"https://reddit.com{post['permalink']}" if post["permalink"] else ""
        ratio = f"{post['upvote_ratio']:.2f}" if post["upvote_ratio"] is not None else "—"
        meta  = (f"**r/{post['subreddit']}** · score={post['score']} · "
                 f"comments={post['num_comments']} · upvote_ratio={ratio} · "
                 f"age={post['age_days']}d" + (f" · [permalink]({link})" if link else ""))
        body  = post["selftext"] if post["selftext"] else "(no body — link/image post)"
        L += [
            f"### Post {i}",
            meta,
            "",
            f"**{post['title']}**",
            "",
            body,
            "",
            "---",
            "",
        ]

    path.write_text("\n".join(L))


# Print stdout summary table (query, pool size, raw total, dedup ratio)
def print_summary(query_results: list[dict]) -> None:
    print("", flush=True)
    print(f"{'Query':<25} {'Pool':>6} {'Raw':>6} {'Dedup':>7}", flush=True)
    print("-" * 50, flush=True)
    for qr in query_results:
        n_raw  = qr["n_raw"]
        n_pool = qr["n_pool"]
        ratio  = f"{n_pool / n_raw:.2f}" if n_raw > 0 else "—"
        print(f"{qr['query_label']:<25} {n_pool:>6} {n_raw:>6} {ratio:>7}", flush=True)
    print("", flush=True)


# Convert query label to filesystem-safe slug (lowercase, /+whitespace → underscore)
def query_slug(label: str) -> str:
    return re.sub(r'[/\s]+', '_', label.lower()).strip('_')


if __name__ == "__main__":
    main()
