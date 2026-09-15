#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

# Mirrors process-docs/discovery/picked_subs.md
PICKS = [
    ("claude",           ["ClaudeAI", "ClaudeCode", "Anthropic", "claude"]),
    ("fastapi",          ["FastAPI", "Python", "learnpython"]),
    ("/btw",             ["ClaudeCode", "ClaudeAI", "Anthropic"]),
    ("context window",   ["LLM", "LocalLLaMA", "LLMDevs", "MachineLearning"]),
    ("machine learning", ["MachineLearning", "learnmachinelearning", "MLQuestions", "deeplearning"]),
    ("rust async tokio", ["rust", "learnrust", "rust_gamedev"]),
    ("tshirts socks",    ["streetwear", "malefashionadvice", "femalefashionadvice", "fashion"]),
]

REPORT_DIR  = Path(__file__).parent / "raw"
TOTAL_CALLS = sum(len(subs) for _, subs in PICKS)  # 25

GH_PATTERN  = re.compile(r'\b(?:https?://)?(?:www\.)?github\.com/[\w\-./]+', re.IGNORECASE)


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

# Run all 25 calls sequentially; filter no-body posts; dedup per query; return result dicts
def run_all_queries(run_ts: datetime) -> list[dict]:
    call_n = 0
    results = []
    for query_label, subs in PICKS:
        seen_ids: set[str] = set()
        pool: list[dict] = []
        sub_stats: list[dict] = []

        for sub in subs:
            call_n += 1
            posts, raw_count, status, latency = fetch_sub_search(sub, query_label)
            contribution = 0
            for post in posts:
                if post["id"] not in seen_ids:
                    seen_ids.add(post["id"])
                    pool.append(post)
                    contribution += 1
            sub_stats.append({
                "sub": sub, "raw": raw_count, "with_body": len(posts),
                "contribution": contribution, "http_status": status,
            })
            print(
                f"[CALL {call_n:02d}/{TOTAL_CALLS}] q={query_label!r} | r/{sub} | "
                f"raw={raw_count} | with_body={len(posts)} | contribution={contribution} | "
                f"HTTP {status} | t={latency:.2f}s",
                flush=True,
            )
            time.sleep(1)

        pool_sorted = sorted(pool, key=lambda p: p["score"], reverse=True)
        n_raw       = sum(s["raw"]       for s in sub_stats)
        n_with_body = sum(s["with_body"] for s in sub_stats)
        n_gh    = sum(1 for p in pool_sorted if count_github_urls(p["selftext"]) > 0)
        n_media = sum(1 for p in pool_sorted if derive_media_marker(p) is not None)
        results.append({
            "query_label": query_label,
            "subs": subs,
            "sub_stats": sub_stats,
            "pool": pool_sorted,
            "n_pool":      len(pool_sorted),
            "n_raw":       n_raw,
            "n_with_body": n_with_body,
            "n_gh":        n_gh,
            "n_media":     n_media,
            "slug": query_slug(query_label),
        })
    return results


# Fetch /r/<sub>/search.json with V1 baseline params; return (posts, raw_count, http_status, latency_s)
def fetch_sub_search(sub: str, query: str) -> tuple[list[dict], int, int, float]:
    t0 = time.time()
    try:
        url = f"{API_BASE}/r/{sub}/search.json"
        params = {"q": query, "sort": "relevance", "t": "all",
                  "limit": 100, "restrict_sr": "true", "type": "link", "raw_json": 1}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        posts, raw_count = parse_posts(resp.json())
        return posts, raw_count, resp.status_code, latency_s
    except Exception:
        return [], 0, -1, round(time.time() - t0, 2)


# Parse data.children; skip posts with no body; return (filtered_posts, raw_count)
def parse_posts(body: dict) -> tuple[list[dict], int]:
    now_ts = datetime.now().timestamp()
    children = body.get("data", {}).get("children", [])
    raw_count = len(children)
    posts = []
    for child in children:
        d = child.get("data", {})
        selftext = d.get("selftext", "") or ""
        if selftext in ("[removed]", "[deleted]"):
            selftext = ""
        if not selftext:
            continue
        created = d.get("created_utc") or 0
        age_days = round((now_ts - created) / 86400) if created else 0
        posts.append({
            "id":                d.get("id", ""),
            "title":             d.get("title", ""),
            "subreddit":         d.get("subreddit", ""),
            "score":             d.get("score") or 0,
            "num_comments":      d.get("num_comments") or 0,
            "upvote_ratio":      d.get("upvote_ratio"),
            "age_days":          age_days,
            "selftext":          selftext,
            "permalink":         d.get("permalink", ""),
            "is_self":           d.get("is_self") or False,
            "post_hint":         d.get("post_hint") or "",
            "url":               d.get("url") or "",
            "domain":            d.get("domain") or "",
            "has_media_metadata": bool(d.get("media_metadata")),
            "has_gallery_data":  bool(d.get("gallery_data")),
        })
    return posts, raw_count


# Count unique GitHub URLs in text (deduplicated); returns 0 for empty text
def count_github_urls(text: str) -> int:
    return len(set(GH_PATTERN.findall(text)))


# Derive media marker string for meta line; returns None for plain self-posts
def derive_media_marker(post: dict) -> str | None:
    if post["is_self"]:
        if post["has_media_metadata"] or post["has_gallery_data"]:
            return "[media: self+attached]"
        return None
    hint = post["post_hint"]
    domain = post["domain"]
    if hint == "image":
        return "[media: image]"
    if "video" in hint:
        return "[media: video]"
    return f"[media: link: {domain}]" if domain else "[media: link]"


def build_query_header_lines(qr: dict, date_str: str) -> list[str]:
    n_raw       = qr["n_raw"]
    n_with_body = qr["n_with_body"]
    n_pool      = qr["n_pool"]
    n_dropped   = n_raw - n_with_body
    dedup_ratio = f"{n_pool / n_with_body:.2f}" if n_with_body > 0 else "—"
    sub_labels  = ", ".join(f"r/{s}" for s in qr["subs"])

    L: list[str] = [
        f'# Pool Dump: "{qr["query_label"]}" — {date_str}',
        "",
        f"Query: `{qr['query_label']}`",
        f"Subs queried: {sub_labels}",
        f"Pool size: {n_pool} posts (after dedup + body filter)",
        f"Dropped (no body): {n_dropped} posts",
        f"Dedup ratio: {dedup_ratio}",
        "",
        "## Per-Sub Contribution",
        "",
        "| Sub | Raw | With body | Contribution |",
        "|---|---|---|---|",
    ]
    for s in qr["sub_stats"]:
        status_note = f" (HTTP {s['http_status']})" if s["http_status"] != 200 else ""
        L.append(f"| r/{s['sub']} | {s['raw']}{status_note} | {s['with_body']} | {s['contribution']} |")
    return L


def build_post_block_lines(post: dict, i: int) -> list[str]:
    link  = f"https://reddit.com{post['permalink']}" if post["permalink"] else ""
    ratio = f"{post['upvote_ratio']:.2f}" if post["upvote_ratio"] is not None else "—"
    gh_count     = count_github_urls(post["selftext"])
    media_marker = derive_media_marker(post)
    markers = []
    if gh_count > 0:
        markers.append(f"[gh: {gh_count}]")
    if media_marker:
        markers.append(media_marker)
    marker_str = (" " + " ".join(markers)) if markers else ""
    meta  = (f"**r/{post['subreddit']}** · score={post['score']} · "
             f"comments={post['num_comments']} · upvote_ratio={ratio} · "
             f"age={post['age_days']}d{marker_str}" + (f" · [permalink]({link})" if link else ""))
    return [
        f"### Post {i}",
        meta,
        "",
        f"**{post['title']}**",
        "",
        post["selftext"],
        "",
        "---",
        "",
    ]


# Write one MD report for a single query's post pool (per-post block format, body-only posts)
def write_query_report(qr: dict, run_ts: datetime) -> None:
    date_str = run_ts.strftime("%Y-%m-%d")
    path = REPORT_DIR / f"07_{qr['slug']}_{date_str}.md"

    L: list[str] = build_query_header_lines(qr, date_str)
    L += ["", "## Full Pool (sorted by score desc)", ""]

    for i, post in enumerate(qr["pool"], 1):
        L += build_post_block_lines(post, i)

    path.write_text("\n".join(L))


# Print stdout summary table (query, raw, with-body, pool, dropped, gh-posts, media-posts)
def print_summary(query_results: list[dict]) -> None:
    print("", flush=True)
    print(f"{'Query':<25} {'Raw':>6} {'W.body':>8} {'Pool':>6} {'Dropped':>9} {'GH':>5} {'Media':>7}", flush=True)
    print("-" * 73, flush=True)
    for qr in query_results:
        n_raw       = qr["n_raw"]
        n_with_body = qr["n_with_body"]
        n_pool      = qr["n_pool"]
        n_dropped   = n_raw - n_with_body
        print(
            f"{qr['query_label']:<25} {n_raw:>6} {n_with_body:>8} {n_pool:>6}"
            f" {n_dropped:>9} {qr['n_gh']:>5} {qr['n_media']:>7}",
            flush=True,
        )
    print("", flush=True)


# Convert query label to filesystem-safe slug (lowercase, /+whitespace → underscore)
def query_slug(label: str) -> str:
    return re.sub(r'[/\s]+', '_', label.lower()).strip('_')


if __name__ == "__main__":
    main()
