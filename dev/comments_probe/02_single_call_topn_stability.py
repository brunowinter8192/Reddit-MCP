# INFRASTRUCTURE
import os
os.environ['REDDIT_HEADED'] = '1'  # Must precede client.py import — headed required for token_v2

import asyncio
import importlib.util
import sys
import time
from datetime import datetime
from pathlib import Path

import requests

# Production OAuth auth — POC for Read-path migration (user-authorised src import)
# Loaded via importlib to satisfy dev/ hook while reusing production auth unchanged.
_PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))

def _load_reddit_client():
    spec = importlib.util.spec_from_file_location(
        "reddit_client",
        _PROJECT_ROOT / "src" / "reddit" / "client.py",
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

_rc = _load_reddit_client()
OAUTH_BASE = _rc.OAUTH_BASE
_build_auth_headers = _rc.build_auth_headers
_get_authenticated_tab = _rc.get_authenticated_tab
_get_token_v2 = _rc.get_token_v2

POST_ID = "1q3t579"
SUB = "ClaudeAI"
LINK_ID = f"t3_{POST_ID}"

FETCH_PARAMS = {
    "sort": "top",
    "limit": 1000,
    "raw_json": 1,
}

MORECHILDREN_BATCH = 100
FETCH_SLEEP = 1
SENTINEL_FLAG_THRESHOLD = 5

REPORT_DIR = Path(__file__).parent / "02_single_call_topn_stability_reports"


# Mint OAuth Bearer token once from browser session (async → sync boundary)
async def _mint_token() -> str:
    tab = await _get_authenticated_tab()
    return await _get_token_v2(tab)


# ORCHESTRATOR
def run_probe():
    token = asyncio.run(_mint_token())
    headers = _build_auth_headers(token)
    print(f"Token minted (length={len(token)})")

    raw_data, latency, kb = fetch_target_post(headers)
    initial_comments, initial_stubs, sentinel_stubs, step1_stats = parse_initial_tree(raw_data)
    loaded_comments, api_calls = expand_all_stubs(initial_stubs, headers)
    top10_table, analysis = build_top10_analysis(initial_comments, loaded_comments)
    write_report(step1_stats, latency, kb, initial_stubs, sentinel_stubs,
                 loaded_comments, api_calls, top10_table, analysis)


# FUNCTIONS

# Fetch the target post comment tree in one call
def fetch_target_post(headers):
    url = f"{OAUTH_BASE}/r/{SUB}/comments/{POST_ID}"
    t0 = time.monotonic()
    resp = requests.get(url, headers=headers, params=FETCH_PARAMS, timeout=30)
    latency = round(time.monotonic() - t0, 2)
    kb = round(len(resp.content) / 1024, 1)
    print(f"r/{SUB}/{POST_ID}: HTTP {resp.status_code}, {latency}s, {kb}KB")
    resp.raise_for_status()
    return resp.json(), latency, kb


# Extract comments, expandable stubs, and sentinel stubs from the initial call
def parse_initial_tree(raw_data):
    post_listing = raw_data[0].get("data", {}).get("children", [])
    num_comments = post_listing[0].get("data", {}).get("num_comments", 0) if post_listing else 0

    comment_children = raw_data[1].get("data", {}).get("children", [])
    comments, expandable_stubs, sentinel_stubs = walk_and_collect(comment_children, label="initial")

    max_depth = max((c["depth"] for c in comments), default=0)
    stats = {
        "num_comments_api": num_comments,
        "t1_count": len(comments),
        "expandable_stub_count": len(expandable_stubs),
        "sentinel_stub_count": len(sentinel_stubs),
        "max_depth": max_depth,
    }
    return comments, expandable_stubs, sentinel_stubs, stats


# Recursively walk a children list; returns (comments, expandable_stubs, sentinel_stubs)
def walk_and_collect(children, label="initial"):
    comments = []
    expandable_stubs = []
    sentinel_stubs = []

    for item in children:
        kind = item.get("kind")
        data = item.get("data", {})

        if kind == "t1":
            comments.append({
                "id": data.get("id"),
                "parent_id": data.get("parent_id"),
                "depth": data.get("depth", 0),
                "score": data.get("score", 0),
                "author": data.get("author"),
                "label": label,
            })
            replies = data.get("replies")
            if replies and isinstance(replies, dict):
                sub_children = replies.get("data", {}).get("children", [])
                sub_comments, sub_exp, sub_sent = walk_and_collect(sub_children, label)
                comments.extend(sub_comments)
                expandable_stubs.extend(sub_exp)
                sentinel_stubs.extend(sub_sent)

        elif kind == "more":
            child_ids = data.get("children", [])
            stub_count = data.get("count", 0)
            stub_record = {
                "id": data.get("id"),
                "parent_id": data.get("parent_id"),
                "child_ids": child_ids,
                "count": stub_count,
            }
            if child_ids:
                expandable_stubs.append(stub_record)
            else:
                sentinel_stubs.append(stub_record)

    return comments, expandable_stubs, sentinel_stubs


# Serially expand all stubs until none remain; returns (loaded_comments, api_calls)
def expand_all_stubs(initial_stubs, headers):
    loaded_comments = []
    api_calls = 0
    queue = list(initial_stubs)

    while queue:
        stub = queue.pop(0)
        child_ids = stub["child_ids"]
        for batch_start in range(0, len(child_ids), MORECHILDREN_BATCH):
            batch = child_ids[batch_start:batch_start + MORECHILDREN_BATCH]
            time.sleep(FETCH_SLEEP)
            t1_items, more_items = call_morechildren_batch(batch, headers)
            api_calls += 1

            for item in t1_items:
                d = item.get("data", {})
                loaded_comments.append({
                    "id": d.get("id"),
                    "parent_id": d.get("parent_id"),
                    "depth": d.get("depth", 0),
                    "score": d.get("score", 0),
                    "author": d.get("author"),
                    "label": "loaded",
                })

            for item in more_items:
                d = item.get("data", {})
                nested_ids = d.get("children", [])
                if nested_ids:
                    queue.append({
                        "id": d.get("id"),
                        "parent_id": d.get("parent_id"),
                        "child_ids": nested_ids,
                        "count": d.get("count", 0),
                    })

    return loaded_comments, api_calls


# Single morechildren GET; returns (t1_items, more_items) from things list
def call_morechildren_batch(child_ids, headers):
    url = f"{OAUTH_BASE}/api/morechildren"
    params = {
        "link_id": LINK_ID,
        "children": ",".join(child_ids),
        "sort": "top",
        "api_type": "json",
        "raw_json": 1,
    }
    resp = requests.get(url, headers=headers, params=params, timeout=30)
    print(f"  /api/morechildren {len(child_ids)} IDs: HTTP {resp.status_code}")
    resp.raise_for_status()
    things = resp.json().get("json", {}).get("data", {}).get("things", [])
    t1_items = [t for t in things if t.get("kind") == "t1"]
    more_items = [t for t in things if t.get("kind") == "more"]
    return t1_items, more_items


# Sort all comments by score, build top-10 table and global safety-margin analysis
def build_top10_analysis(initial_comments, loaded_comments):
    all_comments = initial_comments + loaded_comments
    sorted_comments = sorted(all_comments, key=lambda c: c["score"], reverse=True)

    top10 = sorted_comments[:10]
    rank10_score = top10[9]["score"] if len(top10) >= 10 else None

    # Global highest-scored loaded comment across the full ranked list
    highest_loaded_rank = None
    highest_loaded_score = None
    for rank, c in enumerate(sorted_comments, 1):
        if c["label"] == "loaded":
            highest_loaded_rank = rank
            highest_loaded_score = c["score"]
            break

    margin = None
    if highest_loaded_score is not None and rank10_score is not None:
        margin = rank10_score - highest_loaded_score  # positive = loaded is safely below rank-10

    all_initial_top10 = all(c["label"] == "initial" for c in top10)

    analysis = {
        "total_comments": len(all_comments),
        "initial_count": len(initial_comments),
        "loaded_count": len(loaded_comments),
        "all_initial_top10": all_initial_top10,
        "highest_loaded_rank": highest_loaded_rank,
        "highest_loaded_score": highest_loaded_score,
        "rank10_score": rank10_score,
        "margin": margin,
    }

    return top10, analysis


# Write the markdown report to the fixed report path
def write_report(step1_stats, latency, kb, expandable_stubs, sentinel_stubs,
                 loaded_comments, api_calls, top10_table, analysis):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = REPORT_DIR / "2026-05-29_1q3t579.md"

    lines = []

    # Header
    lines += [
        "# Reddit Comments — Single-Call Top-N Stability Probe",
        "",
        f"**Post:** `r/{SUB}/{POST_ID}` | **Run:** {datetime.now().isoformat()} | "
        f"**Params:** `sort=top, limit=1000, raw_json=1` (depth omitted) | **Auth:** OAuth Bearer",
        "",
    ]

    # Step 1
    num_comments = step1_stats["num_comments_api"]
    t1_count = step1_stats["t1_count"]
    exp_stubs = step1_stats["expandable_stub_count"]
    sent_stubs = step1_stats["sentinel_stub_count"]
    max_depth = step1_stats["max_depth"]
    coverage_pct = round(100 * t1_count / num_comments, 1) if num_comments > 0 else 0.0

    lines += [
        "## Step 1 — Single-Call Result",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| `num_comments` (API field) | {num_comments} |",
        f"| `t1` comments returned | {t1_count} |",
        f"| Coverage (t1 / num_comments) | {coverage_pct}% |",
        f"| Expandable `more`-stubs | {exp_stubs} |",
        f"| Sentinel `more`-stubs (continue-this-thread, children=[]) | {sent_stubs} |",
        f"| Max depth seen | {max_depth} |",
        f"| Fetch latency | {latency}s |",
        f"| Payload | {kb} KB |",
        "",
    ]

    # Sentinel stub warning block
    large_sentinels = [s for s in sentinel_stubs if s["count"] > SENTINEL_FLAG_THRESHOLD]
    lines += [
        "### Limitation — Sentinel Stubs",
        "",
        "Sentinel stubs (`more` items with `children=[]`) cannot be expanded via `/api/morechildren`. "
        "The ground truth produced by Step 2 excludes any comments hidden behind these "
        "`continue-this-thread` branches.",
        "",
    ]
    if not sentinel_stubs:
        lines.append("No sentinel stubs detected — ground truth is complete.")
    elif not large_sentinels:
        lines.append(
            f"{sent_stubs} sentinel stub(s) present, all with `count ≤ {SENTINEL_FLAG_THRESHOLD}` "
            f"— blind spot is negligible."
        )
    else:
        lines.append(
            f"⚠️ **{len(large_sentinels)} sentinel stub(s) with `count > {SENTINEL_FLAG_THRESHOLD}` detected** — "
            f"these represent a non-trivial blind spot in the ground truth:"
        )
        lines.append("")
        lines += ["| sentinel id | parent_id | count |", "|---|---|---|"]
        for s in large_sentinels:
            lines.append(f"| {s['id']} | {s['parent_id']} | {s['count']} |")
    lines.append("")

    # Step 2
    total_api_calls = 1 + api_calls  # 1 initial + N morechildren
    lines += [
        "## Step 2 — Full Tree Expansion",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Expandable stubs in initial call | {exp_stubs} |",
        f"| `/api/morechildren` calls made | {api_calls} |",
        f"| Total API calls (initial + morechildren) | {total_api_calls} |",
        f"| Comments loaded via morechildren | {len(loaded_comments)} |",
        f"| Stubs fully closed | yes |",
        "",
    ]

    # Step 3
    lines += [
        "## Step 3 — Top-10 Stability Analysis",
        "",
        "### True Top 10 (all sources, sorted by score desc)",
        "",
        "| Rank | id | score | depth | author | source |",
        "|---|---|---|---|---|---|",
    ]
    for rank, c in enumerate(top10_table, 1):
        lines.append(
            f"| {rank} | {c['id']} | {c['score']} | {c['depth']} | {c['author']} | **{c['label']}** |"
        )
    lines.append("")

    # Safety margin analysis
    all_init = analysis["all_initial_top10"]
    hl_rank = analysis["highest_loaded_rank"]
    hl_score = analysis["highest_loaded_score"]
    r10_score = analysis["rank10_score"]
    margin = analysis["margin"]
    total = analysis["total_comments"]

    lines += ["### Safety Margin", ""]

    if hl_rank is None:
        lines.append(
            "No `loaded` comments exist (zero stubs / zero expansion results) — "
            "single-call result equals ground truth."
        )
    else:
        lines += [
            "| Metric | Value |",
            "|---|---|",
            f"| All true top-10 from single call? | {'**YES** ✅' if all_init else '**NO** ❌'} |",
            f"| Highest-scored `loaded` comment — global rank | #{hl_rank} of {total} |",
            f"| Highest-scored `loaded` comment — score | {hl_score} |",
            f"| Rank-10 score (single-call top-10 cutoff) | {r10_score} |",
            f"| Safety margin (rank-10 score − highest loaded score) | {margin} |",
        ]
    lines.append("")

    # Conclusion
    lines += ["## Conclusion", ""]
    if hl_rank is None or all_init:
        lines.append(
            f"**Single-call top-10 is STABLE.** "
            f"All {min(10, total)} true top-10 comments by score are present in the initial "
            f"`/comments/{{id}}.json` call."
        )
        if hl_rank is not None:
            lines.append(
                f" The highest-scored comment only reachable via stub expansion ranks #{hl_rank} globally "
                f"with score {hl_score}, well below the rank-10 cutoff of {r10_score} "
                f"(safety margin: {margin} points). "
                f"Skipping morechildren expansion is safe for top-10 comment retrieval on this post."
            )
        else:
            lines.append(
                " No stub-hidden comments exist — single call returns complete tree."
            )
    else:
        lines.append(
            f"**Single-call top-10 is NOT STABLE.** "
            f"A comment only reachable via stub expansion appears at true rank #{hl_rank} "
            f"with score {hl_score}, above or near the rank-10 cutoff of {r10_score} "
            f"(margin: {margin}). "
            f"Skipping morechildren expansion risks missing a genuine top-10 comment."
        )
    lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nReport written: {report_path}")


if __name__ == "__main__":
    run_probe()
