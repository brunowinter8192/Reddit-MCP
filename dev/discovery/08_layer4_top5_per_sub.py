#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import time
from datetime import datetime
from pathlib import Path

import requests

HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}
API_BASE = "https://www.reddit.com"

# Mirrors process-docs/discovery/eyeball_test_suite.md
TUPLES = [
    {"id": 1,  "query": "claude code workflow tips",       "gold_post_id": "1oivjvm", "gold_sub": "ClaudeAI"},
    {"id": 2,  "query": "best claude code skills",          "gold_post_id": "1s51b5u", "gold_sub": "claude"},
    {"id": 3,  "query": "claude code LSP",                  "gold_post_id": "1rh5pcm", "gold_sub": "ClaudeCode"},
    {"id": 4,  "query": "claude code token usage audit",    "gold_post_id": "1sd8t5u", "gold_sub": "ClaudeCode"},
    {"id": 5,  "query": "claude code cache bug",            "gold_post_id": "1s7mitf", "gold_sub": "ClaudeCode"},
    {"id": 6,  "query": "claude code extra usage billing",  "gold_post_id": "1svdm1w", "gold_sub": "ClaudeAI"},
    {"id": 7,  "query": "claude code cheap model delegate", "gold_post_id": "1t1o43w", "gold_sub": "ClaudeAI"},
    {"id": 8,  "query": "claude code reverse engineering",  "gold_post_id": "1ru3irp", "gold_sub": "ClaudeAI"},
    {"id": 9,  "query": "claude code legacy code reverse",  "gold_post_id": "1sfsz67", "gold_sub": "ClaudeAI"},
    {"id": 10, "query": "claude code design judgment",      "gold_post_id": "1rr1069", "gold_sub": "ClaudeAI"},
]
SUBS = ["ClaudeAI", "ClaudeCode", "Anthropic", "claude"]

REPORT_DIR  = Path(__file__).parent / "md"
TOTAL_CALLS = len(TUPLES) * len(SUBS)  # 40

GH_PATTERN = re.compile(r'\b(?:https?://)?(?:www\.)?github\.com/[\w\-./]+', re.IGNORECASE)


# ORCHESTRATOR

# Run 40 calls (10 tuples × 4 subs, limit=5 each), write 10 MD reports, print summary + [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    run_ts = datetime.now()
    print(f"[START] {run_ts.strftime('%Y-%m-%d %H:%M:%S')} | {TOTAL_CALLS} calls planned", flush=True)

    tuple_results = run_all_tuples()

    for tr in tuple_results:
        write_tuple_report(tr, run_ts)

    print_summary(tuple_results)

    n_ok = sum(
        res["http_status"] == 200
        for tr in tuple_results
        for res in tr["sub_results"].values()
    )
    print(f"[DONE] {TOTAL_CALLS} calls | {n_ok} x HTTP 200 | reports: {REPORT_DIR}", flush=True)


# FUNCTIONS

# Run all 40 calls; detect gold post in returned top-5; return list of per-tuple result dicts
def run_all_tuples() -> list[dict]:
    call_n = 0
    results = []
    for tupel in TUPLES:
        sub_results: dict[str, dict] = {}
        gold_found: dict | None = None

        for sub in SUBS:
            call_n += 1
            posts, status, latency = fetch_sub_search(sub, tupel["query"])
            sub_results[sub] = {"posts": posts, "http_status": status, "latency_s": latency}

            if gold_found is None:
                for rank, post in enumerate(posts, 1):
                    if post["post_id"] == tupel["gold_post_id"]:
                        gold_found = {"sub": sub, "rank": rank}
                        break

            gold_flag = f" ⭐ GOLD rank {gold_found['rank']}" if (gold_found and gold_found["sub"] == sub) else ""
            print(
                f"[CALL {call_n:02d}/{TOTAL_CALLS}] tupel={tupel['id']} | r/{sub} | "
                f"n={len(posts)} | HTTP {status} | t={latency:.2f}s{gold_flag}",
                flush=True,
            )
            time.sleep(1)

        results.append({"tuple": tupel, "sub_results": sub_results, "gold_found": gold_found})
    return results


# Fetch /r/<sub>/search.json with limit=5 sort=relevance; return (posts, http_status, latency_s)
def fetch_sub_search(sub: str, query: str) -> tuple[list[dict], int, float]:
    t0 = time.time()
    try:
        url = f"{API_BASE}/r/{sub}/search.json"
        params = {"q": query, "sort": "relevance", "t": "all",
                  "limit": 5, "restrict_sr": "true", "type": "link", "raw_json": 1}
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        latency_s = round(time.time() - t0, 2)
        return parse_posts(resp.json()), resp.status_code, latency_s
    except Exception:
        return [], -1, round(time.time() - t0, 2)


# Parse data.children into post dicts; no body filter; includes post_id field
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
            "post_id":            d.get("id", ""),
            "title":              d.get("title", ""),
            "subreddit":          d.get("subreddit", ""),
            "score":              d.get("score") or 0,
            "num_comments":       d.get("num_comments") or 0,
            "upvote_ratio":       d.get("upvote_ratio"),
            "age_days":           age_days,
            "selftext":           selftext,
            "permalink":          d.get("permalink", ""),
            "is_self":            d.get("is_self") or False,
            "post_hint":          d.get("post_hint") or "",
            "url":                d.get("url") or "",
            "domain":             d.get("domain") or "",
            "has_media_metadata": bool(d.get("media_metadata")),
            "has_gallery_data":   bool(d.get("gallery_data")),
        })
    return posts


# Count unique GitHub URLs in text (deduplicated)
def count_github_urls(text: str) -> int:
    return len(set(GH_PATTERN.findall(text)))


# Derive media marker string; returns None for plain self-posts without attached media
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


def build_tuple_header_lines(tupel: dict, gold_found: dict | None) -> list[str]:
    gold_post_id = tupel["gold_post_id"]
    gold_sub     = tupel["gold_sub"]
    gold_url     = f"https://reddit.com/r/{gold_sub}/comments/{gold_post_id}/"
    gold_status  = (f"YES (rank {gold_found['rank']} in r/{gold_found['sub']})"
                    if gold_found else "NO")

    return [
        f'# Layer-4 Validation — Tupel {tupel["id"]}: "{tupel["query"]}"',
        "",
        f"Query: `{tupel['query']}`",
        f"Expected Gold-Post: `{gold_post_id}` in r/{gold_sub} ([permalink]({gold_url}))",
        f"Gold-Post in top-5? {gold_status}",
        "",
        "---",
        "",
    ]


def build_post_rank_lines(post: dict, rank: int, gold_post_id: str) -> list[str]:
    is_gold     = (post["post_id"] == gold_post_id)
    rank_header = f"### Rank {rank}" + (" — ⭐ GOLD-POST" if is_gold else "")
    link        = f"https://reddit.com{post['permalink']}" if post["permalink"] else ""
    ratio       = f"{post['upvote_ratio']:.2f}" if post["upvote_ratio"] is not None else "—"
    gh_count    = count_github_urls(post["selftext"])
    media_mrk   = derive_media_marker(post)
    markers     = (([f"[gh: {gh_count}]"] if gh_count > 0 else [])
                   + ([media_mrk] if media_mrk else []))
    marker_str  = (" " + " ".join(markers)) if markers else ""
    meta        = (f"**r/{post['subreddit']}** · score={post['score']} · "
                   f"comments={post['num_comments']} · upvote_ratio={ratio} · "
                   f"age={post['age_days']}d{marker_str}"
                   + (f" · [permalink]({link})" if link else ""))
    body        = post["selftext"] if post["selftext"] else "(no body — link/image post)"
    return [rank_header, meta, "", f"**{post['title']}**", "", body, "", "---", ""]


def build_sub_section_lines(sub: str, res: dict, gold_post_id: str) -> list[str]:
    posts = res["posts"]
    L: list[str] = [f"## r/{sub} (top 5 by Reddit relevance)", ""]

    if not posts:
        L += ["*(no results)*", ""]
        return L

    for rank, post in enumerate(posts, 1):
        L += build_post_rank_lines(post, rank, gold_post_id)
    return L


# Write one MD report for a single tuple (all 4 subs, top-5 each, gold marked)
def write_tuple_report(tr: dict, run_ts: datetime) -> None:
    tupel    = tr["tuple"]
    date_str = run_ts.strftime("%Y-%m-%d")
    path     = REPORT_DIR / f"08_tupel_{tupel['id']}_{query_slug(tupel['query'])}_{date_str}.md"

    L: list[str] = build_tuple_header_lines(tupel, tr["gold_found"])

    for sub in SUBS:
        L += build_sub_section_lines(sub, tr["sub_results"][sub], tupel["gold_post_id"])

    path.write_text("\n".join(L))


# Print stdout summary: per tuple — HIT/MISS + sub + rank
def print_summary(tuple_results: list[dict]) -> None:
    print("", flush=True)
    print(f"{'T':>2}  {'Query':<38} {'top-5?':<6}  Sub + Rank", flush=True)
    print("-" * 72, flush=True)
    for tr in tuple_results:
        tupel = tr["tuple"]
        gf    = tr["gold_found"]
        hit   = "YES" if gf else "NO"
        where = f"r/{gf['sub']} rank {gf['rank']}" if gf else "—"
        print(f"{tupel['id']:>2}  {tupel['query']:<38} {hit:<6}  {where}", flush=True)
    print("", flush=True)


# Convert query label to filesystem-safe slug (lowercase, non-alphanumeric → underscore)
def query_slug(label: str) -> str:
    return re.sub(r'[^a-z0-9]+', '_', label.lower()).strip('_')


if __name__ == "__main__":
    main()
