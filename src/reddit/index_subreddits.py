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
)

RAG_ROOT    = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG")
RAG_PYTHON  = RAG_ROOT / "venv" / "bin" / "python"
RAG_CLI     = Path.home() / ".local" / "bin" / "rag-cli"
RAG_DOC_DIR = RAG_ROOT / "data" / "documents" / "reddit_posts"
LIMIT       = 5


# ORCHESTRATOR

# Fan-out fetch across N subreddits, dedup against existing collection, index net-new posts
def index_subreddits_workflow(query: str, subreddits: list[str], skip_index: bool = False) -> list[TextContent]:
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


# Fetch top-5-by-relevance from each sub; 1s sleep between calls; return raw post list
def fetch_all_subs(query: str, subreddits: list[str], headers: dict) -> list[dict]:
    seen: dict[str, dict] = {}
    for sub in subreddits:
        raw = fetch_sub_posts(sub, query, headers)
        for post in raw:
            pid = post.get("id", "")
            if pid and pid not in seen:
                selftext = str(post.get("selftext") or "")
                if selftext in ("[removed]", "[deleted]"):
                    selftext = ""
                post["selftext"] = selftext
                seen[pid] = post
        logging.info(f"index_subreddits: r/{sub}: {len(raw)} returned, {len(seen)} unique IDs so far")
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


# Glob existing MDs; extract post_id and title-hash per file; return two frozen sets
def read_existing_state() -> tuple[set[str], set[int]]:
    post_ids:     set[str] = set()
    title_hashes: set[int] = set()
    id_re    = re.compile(r"^\*\*Post ID:\*\* (\w+)", re.MULTILINE)
    title_re = re.compile(r"^# (.+)$", re.MULTILINE)
    for md_path in RAG_DOC_DIR.glob("*.md"):
        text = md_path.read_text(encoding="utf-8")
        m_id = id_re.search(text)
        if m_id:
            post_ids.add(m_id.group(1))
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


# Render one post dict as Markdown (title/meta header + selftext verbatim)
def build_markdown(post: dict) -> str:
    created = datetime.fromtimestamp(
        float(post.get("created_utc") or 0), tz=timezone.utc
    ).strftime("%Y-%m-%d")
    lines = [
        f"# {post.get('title', '')}",
        "",
        f"**Subreddit:** r/{post.get('subreddit', '')}",
        f"**Post ID:** {post.get('id', '')}",
        f"**Author:** u/{post.get('author', '')}",
        f"**Score:** {post.get('score') or 0} | **Comments:** {post.get('num_comments') or 0}",
        f"**Created:** {created}",
        f"**Permalink:** https://reddit.com{post.get('permalink', '')}",
        f"**URL:** {post.get('url', '')}",
    ]
    selftext = str(post.get("selftext", "")).strip()
    if selftext:
        lines += ["", "---", "", selftext]
    return "\n".join(lines)


# Write per-post MDs directly into RAG_DOC_DIR
def write_new_posts(posts: list[dict]) -> None:
    for post in posts:
        fname = f"{post.get('subreddit', 'unknown')}__{post.get('id', 'unknown')}.md"
        (RAG_DOC_DIR / fname).write_text(build_markdown(post), encoding="utf-8")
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
