# INFRASTRUCTURE
import time
from pathlib import Path

import requests

from fetch_inspect_report import write_report
from fetch_inspect_tree import (
    REDDIT_BASE,
    UA,
    FETCH_SLEEP,
    compute_all_stats,
    expand_one_stub,
    extract_structural_example,
)

POSTS_DIR = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG/data/documents/reddit_posts")

CLAUDE_SUBS = {"ClaudeAI", "ClaudeCode", "Anthropic", "claude"}

FETCH_PARAMS = {
    "sort": "confidence",
    "limit": 500,
    "depth": 10,
    "raw_json": 1,
}


# ORCHESTRATOR
def run_probe():
    test_posts = discover_test_posts()
    print(f"Test set: {len(test_posts)} posts across {len(CLAUDE_SUBS)} subs\n")

    fetch_results = fetch_all_posts(test_posts)
    stats = compute_all_stats(fetch_results)
    morechildren_result = expand_one_stub(fetch_results, stats)
    structural_example = extract_structural_example(fetch_results, stats)
    write_report(test_posts, stats, morechildren_result, structural_example)


# FUNCTIONS

# Parse filenames to (sub, post_id) pairs filtered to CLAUDE_SUBS
def discover_test_posts():
    posts = []
    for md in sorted(POSTS_DIR.glob("*.md")):
        parts = md.stem.split("__", 1)
        if len(parts) == 2:
            sub, post_id = parts
            if sub in CLAUDE_SUBS:
                posts.append((sub, post_id))
    return posts


# Fetch comment tree for one post, return (raw_data, latency, kb)
def fetch_one_post(sub, post_id):
    url = f"{REDDIT_BASE}/r/{sub}/comments/{post_id}.json"
    headers = {"User-Agent": UA}
    t0 = time.monotonic()
    resp = requests.get(url, headers=headers, params=FETCH_PARAMS, timeout=30)
    latency = round(time.monotonic() - t0, 2)
    kb = round(len(resp.content) / 1024, 1)
    print(f"r/{sub}/{post_id}: HTTP {resp.status_code}, {latency}s, payload {kb}KB")
    resp.raise_for_status()
    return resp.json(), latency, kb


# Fetch all test posts with FETCH_SLEEP between calls
def fetch_all_posts(test_posts):
    results = []
    for i, (sub, post_id) in enumerate(test_posts):
        raw_data, latency, kb = fetch_one_post(sub, post_id)
        results.append({"sub": sub, "post_id": post_id, "raw_data": raw_data, "latency": latency, "kb": kb})
        if i < len(test_posts) - 1:
            time.sleep(FETCH_SLEEP)
    return results


if __name__ == "__main__":
    run_probe()
