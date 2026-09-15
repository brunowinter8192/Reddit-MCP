# INFRASTRUCTURE
import time

import requests

REDDIT_BASE = "https://www.reddit.com"
UA = "MCP-Reddit/1.0 (Read-Only)"

FETCH_SLEEP = 1

STRUCTURAL_FIELDS = [
    "id", "author", "score", "created_utc", "body", "depth", "parent_id",
    "link_id", "controversiality", "gilded", "distinguished", "stickied",
    "is_submitter", "permalink",
]


# FUNCTIONS

# Recursively walk comment tree, accumulate t1/more stats at each depth
def walk_tree(children, depth=0):
    t1_total = 0
    t1_by_depth = {}
    more_stub_count = 0
    more_hidden_estimate = 0
    max_depth_seen = 0

    for item in children:
        kind = item.get("kind")
        data = item.get("data", {})

        if kind == "t1":
            t1_total += 1
            t1_by_depth[depth] = t1_by_depth.get(depth, 0) + 1
            if depth > max_depth_seen:
                max_depth_seen = depth

            replies = data.get("replies")
            if replies and isinstance(replies, dict):
                sub_children = replies.get("data", {}).get("children", [])
                sub = walk_tree(sub_children, depth + 1)
                t1_total += sub["t1_total"]
                more_stub_count += sub["more_stub_count"]
                more_hidden_estimate += sub["more_hidden_estimate"]
                if sub["max_depth_seen"] > max_depth_seen:
                    max_depth_seen = sub["max_depth_seen"]
                for d, cnt in sub["t1_by_depth"].items():
                    t1_by_depth[d] = t1_by_depth.get(d, 0) + cnt

        elif kind == "more":
            more_stub_count += 1
            more_hidden_estimate += data.get("count", 0)

    return {
        "t1_total": t1_total,
        "t1_by_depth": t1_by_depth,
        "more_stub_count": more_stub_count,
        "more_hidden_estimate": more_hidden_estimate,
        "max_depth_seen": max_depth_seen,
    }


# Compute per-post stats dict from one fetch result entry
def compute_post_stats(r):
    raw_data = r["raw_data"]
    post_children = raw_data[0].get("data", {}).get("children", [])
    num_comments_api = post_children[0].get("data", {}).get("num_comments", 0) if post_children else 0

    comment_children = raw_data[1].get("data", {}).get("children", [])
    tree = walk_tree(comment_children)

    coverage = round(100 * tree["t1_total"] / num_comments_api, 1) if num_comments_api > 0 else 0.0

    return {
        "sub": r["sub"],
        "post_id": r["post_id"],
        "t1_total": tree["t1_total"],
        "t1_by_depth": tree["t1_by_depth"],
        "more_stub_count": tree["more_stub_count"],
        "more_hidden_estimate": tree["more_hidden_estimate"],
        "max_depth_seen": tree["max_depth_seen"],
        "num_comments_api": num_comments_api,
        "coverage_pct": coverage,
    }


# Compute stats for all fetch results
def compute_all_stats(fetch_results):
    return [compute_post_stats(r) for r in fetch_results]


# Find first more-stub in tree via DFS (top-level items checked before recursing)
def find_first_more_stub(children):
    for item in children:
        if item.get("kind") == "more":
            return item
        if item.get("kind") == "t1":
            replies = item.get("data", {}).get("replies")
            if replies and isinstance(replies, dict):
                found = find_first_more_stub(replies.get("data", {}).get("children", []))
                if found:
                    return found
    return None


def select_expand_candidate(stats):
    return max(stats, key=lambda s: (s["more_stub_count"], s["more_hidden_estimate"]))


def find_expand_stub_data(fetch_results, candidate):
    raw_data = next(r["raw_data"] for r in fetch_results if r["post_id"] == candidate["post_id"])
    comment_children = raw_data[1].get("data", {}).get("children", [])
    return find_first_more_stub(comment_children)


def call_morechildren(post_id, child_ids):
    url = f"{REDDIT_BASE}/api/morechildren"
    headers = {"User-Agent": UA}
    params = {
        "link_id": f"t3_{post_id}",
        "children": ",".join(child_ids),
        "sort": "confidence",
        "api_type": "json",
        "raw_json": 1,
    }
    t0 = time.monotonic()
    resp = requests.get(url, headers=headers, params=params, timeout=30)
    latency = round(time.monotonic() - t0, 2)
    print(f"/api/morechildren: HTTP {resp.status_code}, {latency}s")
    resp.raise_for_status()

    things = resp.json().get("json", {}).get("data", {}).get("things", [])
    t1_count = sum(1 for t in things if t.get("kind") == "t1")
    more_count = sum(1 for t in things if t.get("kind") == "more")
    return {
        "stub_child_ids_sent": len(child_ids),
        "http_status": resp.status_code,
        "latency": latency,
        "morechildren_t1_count": t1_count,
        "morechildren_more_count": more_count,
        "morechildren_total_things": len(things),
        "error": None,
        "skipped": False,
    }


# Call /api/morechildren on the post with the most stubs
def expand_one_stub(fetch_results, stats):
    candidate = select_expand_candidate(stats)
    chosen_post = f"r/{candidate['sub']}/{candidate['post_id']}"

    if candidate["more_stub_count"] == 0:
        return {
            "chosen_post": chosen_post,
            "skipped": True,
            "reason": "no more-stubs found in any post — all posts achieved full initial coverage",
        }

    first_stub = find_expand_stub_data(fetch_results, candidate)

    if not first_stub:
        return {
            "chosen_post": chosen_post,
            "skipped": True,
            "reason": "stub recorded in stats but not found in second tree walk",
        }

    stub_data = first_stub.get("data", {})
    child_ids = stub_data.get("children", [])[:100]
    stub_count_field = stub_data.get("count", 0)

    if not child_ids:
        return {
            "chosen_post": chosen_post,
            "stub_count_field": stub_count_field,
            "skipped": True,
            "reason": "stub data.children list is empty (sentinel stub with no expansion IDs)",
        }

    print(f"\nExpanding stub: {chosen_post}, {len(child_ids)} child IDs, stub.count={stub_count_field}")
    time.sleep(FETCH_SLEEP)

    try:
        result = call_morechildren(candidate["post_id"], child_ids)
        return {"chosen_post": chosen_post, "stub_count_field": stub_count_field, **result}
    except Exception as e:
        return {
            "chosen_post": chosen_post,
            "stub_child_ids_sent": len(child_ids),
            "stub_count_field": stub_count_field,
            "error": str(e),
            "skipped": False,
        }


# Extract first 3 top-level comments from the smallest post for structural inspection
def extract_structural_example(fetch_results, stats):
    candidates = [s for s in stats if s["t1_total"] > 0]
    if not candidates:
        return {"skipped": True, "reason": "no posts with any comments"}

    smallest = min(candidates, key=lambda s: s["t1_total"])
    raw_data = next(r["raw_data"] for r in fetch_results if r["post_id"] == smallest["post_id"])

    top_level_t1 = [
        c for c in raw_data[1].get("data", {}).get("children", [])
        if c.get("kind") == "t1"
    ][:3]

    examples = []
    for c in top_level_t1:
        d = c.get("data", {})
        fields = {}
        for key in STRUCTURAL_FIELDS:
            if key in d:
                val = d[key]
                if key == "body" and isinstance(val, str) and len(val) > 300:
                    val = val[:300] + "…"
                fields[key] = val

        replies = d.get("replies")
        has_replies = isinstance(replies, dict)
        reply_count = len(replies.get("data", {}).get("children", [])) if has_replies else 0

        examples.append({
            "fields": fields,
            "has_replies": has_replies,
            "reply_count_next_level": reply_count,
        })

    return {
        "post_id": smallest["post_id"],
        "sub": smallest["sub"],
        "t1_total": smallest["t1_total"],
        "comments": examples,
    }
