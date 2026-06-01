# INFRASTRUCTURE
import asyncio
import logging
import os
import re
import subprocess
import time
from pathlib import Path

os.environ['REDDIT_HEADED'] = '1'  # headed required — headless blocks token_v2 (see OldThemes/reddit_oauth_headed_auth)

import requests
from mcp.types import TextContent

# From client.py: OAuth read path (headed Chrome → token_v2 → oauth.reddit.com)
from src.reddit.client import (
    OAUTH_BASE,
    build_auth_headers,
    get_authenticated_tab,
    get_token_v2,
    keyword_fallback,
)

RAG_ROOT    = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG")
RAG_PYTHON  = RAG_ROOT / "venv" / "bin" / "python"
RAG_CLI     = Path.home() / ".local" / "bin" / "rag-cli"
RAG_DOC_DIR = RAG_ROOT / "data" / "documents" / "reddit_posts"
LIMIT       = 5


# ORCHESTRATOR

# Fan-out fetch across N subreddits, dedup against existing collection, index net-new posts
def index_subreddits_workflow(query: str, subreddits: list[str], skip_index: bool = False) -> list[TextContent]:
    if not query.split()[:3]:
        return [TextContent(type="text", text="Empty query — provide 1-3 keywords.")]
    logging.info(f"index_subreddits: query={query}, subreddits={subreddits}")
    RAG_DOC_DIR.mkdir(parents=True, exist_ok=True)

    t_index_start = time.time()

    token = asyncio.run(_mint_token())
    headers = build_auth_headers(token)

    raw_posts = fetch_all_subs(query, subreddits, headers)
    existing_post_ids, existing_title_hashes = read_existing_state()
    filtered, id_drops, hash_drops = filter_against_existing(
        raw_posts, existing_post_ids, existing_title_hashes
    )
    new_posts, f4a_drops = dedup_f4a(filtered)
    new_posts = fetch_all_comments(new_posts, headers)
    write_new_posts(new_posts)

    index_duration = round(time.time() - t_index_start, 1)
    skipped_total = id_drops + hash_drops

    if skip_index:
        summary = (
            f"Wrote {len(new_posts)} new post MDs "
            f"({len(raw_posts) - len(new_posts)} skipped: "
            f"{id_drops} post_id duplicates, "
            f"{hash_drops} title-hash duplicates; "
            f"{f4a_drops} intra-batch F4A crossposts). "
            f"Indexing skipped (--skip-index).\n\n"
            f"Run details:\n"
            f"- Query: {query}\n"
            f"- Subreddits ({len(subreddits)}): {', '.join(subreddits)}\n"
            f"- Duration: {index_duration}s"
        )
    else:
        new_chunks = run_index()
        total_mds, total_chunks = get_collection_stats()
        summary = (
            f"Indexed {len(new_posts)} new posts "
            f"({len(raw_posts) - len(new_posts)} skipped: "
            f"{id_drops} post_id duplicates, "
            f"{hash_drops} title-hash duplicates against prior collection; "
            f"{f4a_drops} intra-batch F4A crossposts).\n"
            f"Collection now: {total_mds} MDs, {total_chunks} chunks total.\n\n"
            f"Run details:\n"
            f"- Query: {query}\n"
            f"- Subreddits ({len(subreddits)}): {', '.join(subreddits)}\n"
            f"- Indexing duration: {index_duration}s\n"
            f"- New chunks added this run: {new_chunks}"
        )
    return [TextContent(type="text", text=summary)]


# FUNCTIONS

# Mint OAuth Bearer token via headed Chrome browser session
async def _mint_token() -> str:
    tab = await get_authenticated_tab()
    return await get_token_v2(tab)


# Fetch top-5-by-relevance from each sub with keyword fallback; 1s sleep between calls; return raw post list
def fetch_all_subs(query: str, subreddits: list[str], headers: dict) -> list[dict]:
    seen: dict[str, dict] = {}
    for sub in subreddits:
        def _fetch(kw_query: str, _sub=sub) -> list:
            return fetch_sub_posts(_sub, kw_query, headers)
        raw, kw_level = keyword_fallback(query, _fetch)
        for post in raw:
            pid = post.get("id", "")
            if pid and pid not in seen:
                selftext = str(post.get("selftext") or "")
                if selftext in ("[removed]", "[deleted]"):
                    selftext = ""
                post["selftext"] = selftext
                seen[pid] = post
        logging.info(f"index_subreddits: r/{sub}: keyword_level={kw_level}, posts_found={len(raw)}, unique_so_far={len(seen)}")
        time.sleep(1)
    return list(seen.values())


# Fetch /r/<sub>/search sort=relevance limit=5 via OAuth; return raw child data list
def fetch_sub_posts(sub: str, query: str, headers: dict) -> list[dict]:
    url    = f"{OAUTH_BASE}/r/{sub}/search"
    params = {"q": query, "sort": "relevance", "t": "all",
              "limit": LIMIT, "restrict_sr": "true", "type": "link", "raw_json": 1}
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=15)
        resp.raise_for_status()
        return [child["data"] for child in resp.json()["data"]["children"]]
    except Exception as exc:
        logging.warning(f"index_subreddits: r/{sub} fetch failed: {exc}")
        return []


# Glob existing MDs; parse post_id from filename, title-hash from # heading; return two frozen sets
def read_existing_state() -> tuple[set[str], set[int]]:
    post_ids:     set[str] = set()
    title_hashes: set[int] = set()
    title_re = re.compile(r"^# (.+)$", re.MULTILINE)
    for md_path in RAG_DOC_DIR.glob("*.md"):
        stem = md_path.stem  # "{sub}__{post_id}"
        if "__" in stem:
            post_ids.add(stem.split("__", 1)[1])
        text = md_path.read_text(encoding="utf-8")
        m_title = title_re.search(text)
        if m_title:
            title_hashes.add(hash(m_title.group(1).lower().strip()))
    return post_ids, title_hashes


# Drop posts whose id or title-hash already exists in collection; return (survivors, id_drops, hash_drops)
def filter_against_existing(
    posts: list[dict],
    existing_post_ids: set[str],
    existing_title_hashes: set[int],
) -> tuple[list[dict], int, int]:
    survivors  = []
    id_drops   = 0
    hash_drops = 0
    for post in posts:
        if post.get("id", "") in existing_post_ids:
            id_drops += 1
            continue
        if hash(post.get("title", "").lower().strip()) in existing_title_hashes:
            hash_drops += 1
            continue
        survivors.append(post)
    return survivors, id_drops, hash_drops


# Group by hash(title.lower().strip()); keep highest-score per group; return (survivors, dropped)
def dedup_f4a(posts: list[dict]) -> tuple[list[dict], int]:
    hash_groups: dict[int, list[dict]] = {}
    for post in posts:
        h = hash(post.get("title", "").lower().strip())
        hash_groups.setdefault(h, []).append(post)
    survivors = []
    dropped   = 0
    for group in hash_groups.values():
        keeper = max(group, key=lambda p: p.get("score") or 0)
        survivors.append(keeper)
        dropped += len(group) - 1
    return survivors, dropped


# Fetch top comments for each post; attach _comments_md; 1s sleep between calls
def fetch_all_comments(posts: list[dict], headers: dict) -> list[dict]:
    result = []
    for i, post in enumerate(posts):
        sub     = post.get("subreddit", "")
        post_id = post.get("id", "")
        comments_md = fetch_post_comments_md(sub, post_id, headers)
        result.append({**post, "_comments_md": comments_md})
        if i < len(posts) - 1:
            time.sleep(1)
    return result


# Fetch comment tree for one post via OAuth; return rendered MD block or ""
def fetch_post_comments_md(sub: str, post_id: str, headers: dict) -> str:
    url    = f"{OAUTH_BASE}/r/{sub}/comments/{post_id}"
    params = {"sort": "top", "limit": 1000, "raw_json": 1}
    try:
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        resp.raise_for_status()
        comments = collect_comments(resp.json())
        logging.info(f"index_subreddits: r/{sub}/{post_id}: comments_fetched={len(comments)}, top10={min(10, len(comments))}")
        return render_comments_md(comments)
    except Exception as exc:
        logging.warning(f"index_subreddits: r/{sub}/{post_id} comments failed: {exc}")
        return ""


# Extract flat comment list from raw two-element API response
def collect_comments(raw_data: list) -> list[dict]:
    children = raw_data[1].get("data", {}).get("children", [])
    return walk_comments(children)


# Recursively walk t1 children; skip more-stubs; return flat list with (id, parent_id, depth, score, author, body)
def walk_comments(children: list) -> list[dict]:
    result = []
    for item in children:
        if item.get("kind") != "t1":
            continue
        data = item.get("data", {})
        result.append({
            "id":        data.get("id", ""),
            "parent_id": data.get("parent_id", ""),
            "depth":     data.get("depth", 0),
            "score":     data.get("score", 0),
            "author":    data.get("author", "[deleted]"),
            "body":      data.get("body", ""),
        })
        replies = data.get("replies")
        if replies and isinstance(replies, dict):
            result.extend(walk_comments(replies.get("data", {}).get("children", [])))
    return result


# Render top-10-by-score comments as tree-grouped MD block (design-v3)
def render_comments_md(comments: list[dict]) -> str:
    if not comments:
        return ""

    top10 = sorted(comments, key=lambda c: c["score"], reverse=True)[:10]
    top10_fullids = {f"t1_{c['id']}" for c in top10}

    depth0_picks = sorted(
        [c for c in top10 if c["depth"] == 0],
        key=lambda c: c["score"], reverse=True,
    )
    children_of: dict[str, list[dict]] = {}
    orphans: list[dict] = []
    for c in top10:
        if c["depth"] == 0:
            continue
        if c["parent_id"] in top10_fullids:
            children_of.setdefault(c["parent_id"], []).append(c)
        else:
            orphans.append(c)

    lines: list[str] = ["## Top Comments (10 score-sorted, tree-grouped)", ""]

    def render_node(c: dict, level: int) -> None:
        heading = "#" * (3 + min(level, 2))
        prefix  = ("↳↳ " if level >= 2 else "↳ " if level == 1 else "")
        lines.append(f"{heading} {prefix}u/{c['author']} (score {c['score']})")
        lines.append("")
        lines.append(c["body"].strip())
        lines.append("")
        fullid = f"t1_{c['id']}"
        for child in sorted(children_of.get(fullid, []), key=lambda x: x["score"], reverse=True):
            render_node(child, level + 1)

    for c in depth0_picks:
        render_node(c, 0)

    if orphans:
        lines += ["---", "", "## Standalone replies (parent not in top 10)", ""]
        for c in sorted(orphans, key=lambda x: x["score"], reverse=True):
            render_node(c, c["depth"])

    return "\n".join(lines)


# Render one post dict as Markdown — title + selftext + comments block (design-v3: no metadata)
def build_markdown(post: dict) -> str:
    lines = [f"# {post.get('title', '')}"]
    selftext = str(post.get("selftext", "")).strip()
    if selftext:
        lines += ["", "---", "", selftext]
    comments_md = post.get("_comments_md", "")
    if comments_md:
        lines += ["", "---", "", comments_md]
    return "\n".join(lines)


# Write per-post MDs directly into RAG_DOC_DIR; log MD byte-size per post
def write_new_posts(posts: list[dict]) -> None:
    for post in posts:
        sub  = post.get("subreddit", "unknown")
        pid  = post.get("id", "unknown")
        md   = build_markdown(post)
        logging.info(f"index_subreddits: r/{sub}/{pid}: md_bytes={len(md.encode('utf-8'))}")
        (RAG_DOC_DIR / f"{sub}__{pid}.md").write_text(md, encoding="utf-8")
    logging.info(f"index_subreddits: wrote {len(posts)} new MDs to {RAG_DOC_DIR}")


# Run workflow.py index-dir (incremental — no --force); return new chunk count from stdout
def run_index() -> int:
    result = subprocess.run(
        [str(RAG_PYTHON), "workflow.py", "index-dir",
         "--input", "data/documents/reddit_posts"],
        capture_output=True, text=True, cwd=str(RAG_ROOT),
    )
    if result.returncode != 0:
        logging.warning(f"index_subreddits: workflow.py non-zero exit: {result.stderr[:300]}")
    return parse_chunk_count(result.stdout)


# Parse chunk count from workflow.py index-dir stdout
def parse_chunk_count(stdout: str) -> int:
    m = re.search(r"Done: \d+ files indexed \((\d+) chunks\)", stdout)
    return int(m.group(1)) if m else 0


# Return (md_count, total_chunks) from collection dir glob and rag-cli list_collections
def get_collection_stats() -> tuple[int, int]:
    md_count = len(list(RAG_DOC_DIR.glob("*.md")))
    try:
        result = subprocess.run(
            [str(RAG_CLI), "list_collections"],
            capture_output=True, text=True, cwd=str(RAG_ROOT),
        )
        m = re.search(r"reddit_posts\s*\((\d+) chunks\)", result.stdout)
        total_chunks = int(m.group(1)) if m else 0
    except Exception as exc:
        logging.warning(f"index_subreddits: rag-cli list_collections failed: {exc}")
        total_chunks = 0
    return md_count, total_chunks
