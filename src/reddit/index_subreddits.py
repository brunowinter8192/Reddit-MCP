# INFRASTRUCTURE
import logging
import re
import subprocess
import time
from pathlib import Path

from src.reddit.client import get_read_headers

from src.reddit.fetch_posts import fetch_all_comments, fetch_all_subs

from src.reddit.render_posts import build_markdown, format_date

RAG_ROOT    = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/rag-cli")
RAG_CLI     = Path.home() / ".local" / "bin" / "rag-cli"
COLLECTION  = "reddit-cli-posts"
RAG_DOC_DIR = RAG_ROOT / "data" / "documents" / COLLECTION


# ORCHESTRATOR

def index_subreddits_workflow(query: str, subreddits: list[str], skip_index: bool = False, limit: int = 5, sort_by: str = "relevance") -> str:
    empty_message = check_query(query)
    if empty_message:
        return empty_message
    log_start(query, subreddits, sort_by)
    prepare_doc_dir()
    t_index_start = time.time()
    headers = get_read_headers()
    raw_posts = fetch_all_subs(query, subreddits, headers, limit, sort_by)
    existing_post_ids, existing_title_hashes = read_existing_state()
    filtered, id_drops, hash_drops = filter_against_existing(
        raw_posts, existing_post_ids, existing_title_hashes
    )
    new_posts, f4a_drops = dedup_f4a(filtered)
    new_posts = fetch_all_comments(new_posts, headers)
    write_new_posts(new_posts)
    index_duration = elapsed_seconds(t_index_start)
    new_chunks, total_mds, total_chunks = index_into_rag(skip_index)
    return build_summary(new_posts, raw_posts, id_drops, hash_drops, f4a_drops, index_duration, skip_index, query, subreddits, new_chunks, total_mds, total_chunks, sort_by)


# FUNCTIONS

def check_query(query: str) -> str:
    if not query.split()[:3]:
        return "Empty query — provide 1-3 keywords."
    return ""


def log_start(query: str, subreddits: list[str], sort_by: str) -> None:
    logging.info(f"index_subreddits: query={query}, subreddits={subreddits}, sort_by={sort_by}")


def prepare_doc_dir() -> None:
    RAG_DOC_DIR.mkdir(parents=True, exist_ok=True)


def read_existing_state() -> tuple[set[str], set[int]]:
    post_ids:     set[str] = set()
    title_hashes: set[int] = set()
    title_re = re.compile(r"^# (.+)$", re.MULTILINE)
    for md_path in RAG_DOC_DIR.glob("*.md"):
        stem = md_path.stem
        parts = stem.split("__")
        if len(parts) >= 2:
            post_ids.add(parts[1])
        text = md_path.read_text(encoding="utf-8")
        m_title = title_re.search(text)
        if m_title:
            title_hashes.add(hash(m_title.group(1).lower().strip()))
    return post_ids, title_hashes


def filter_against_existing(
    posts: list[dict],
    existing_post_ids: set[str],
    existing_title_hashes: set[int],
) -> tuple[list[dict], int, int]:
    survivors  = []
    id_drops   = 0
    hash_drops = 0
    for post in posts:
        if post["id"] in existing_post_ids:
            id_drops += 1
            continue
        if hash(post["title"].lower().strip()) in existing_title_hashes:
            hash_drops += 1
            continue
        survivors.append(post)
    return survivors, id_drops, hash_drops


def dedup_f4a(posts: list[dict]) -> tuple[list[dict], int]:
    hash_groups: dict[int, list[dict]] = {}
    for post in posts:
        h = hash(post["title"].lower().strip())
        hash_groups.setdefault(h, []).append(post)
    survivors = []
    dropped   = 0
    for group in hash_groups.values():
        keeper = max(group, key=lambda p: p["score"])
        survivors.append(keeper)
        dropped += len(group) - 1
    return survivors, dropped


def write_new_posts(posts: list[dict]) -> None:
    for post in posts:
        sub  = post["subreddit"]
        pid  = post["id"]
        md   = build_markdown(post)
        date = format_date(post["created_utc"])
        filename = f"{sub}__{pid}__{date}.md"
        logging.info(f"index_subreddits: r/{sub}/{pid}: md_bytes={len(md.encode('utf-8'))}")
        (RAG_DOC_DIR / filename).write_text(md, encoding="utf-8")
    logging.info(f"index_subreddits: wrote {len(posts)} new MDs to {RAG_DOC_DIR}")


def elapsed_seconds(t_start: float) -> float:
    return round(time.time() - t_start, 1)


def index_into_rag(skip_index: bool) -> tuple[int, int, int]:
    if skip_index:
        return 0, 0, 0
    new_chunks = run_index()
    total_mds, total_chunks = get_collection_stats()
    return new_chunks, total_mds, total_chunks


def run_index() -> int:
    result = subprocess.run(
        [str(RAG_CLI), "index", "--collection", COLLECTION],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        stderr = result.stderr.strip()
        busy = any(w in stderr.lower() for w in ("busy", "locked", "in use"))
        reason = "RAG server busy or DB locked" if busy else f"rag-cli index failed (exit {result.returncode})"
        raise RuntimeError(
            f"INDEXING BLOCKED — {reason}.\n"
            f"Posts fetched and staged as MD files (not lost).\n"
            f"Retry when free: rag-cli index --collection {COLLECTION}\n"
            f"Details: {stderr[:300]}"
        )
    return parse_chunk_count(result.stdout)


def parse_chunk_count(stdout: str) -> int:
    m = re.search(r"Done: \d+ files indexed \((\d+) chunks\)", stdout)
    if not m:
        raise ValueError(f"rag-cli index output has no chunk count: {stdout[:300]}")
    return int(m.group(1))


def get_collection_stats() -> tuple[int, int]:
    md_count = len(list(RAG_DOC_DIR.glob("*.md")))
    result = subprocess.run(
        [str(RAG_CLI), "list_collections"],
        capture_output=True, text=True, cwd=str(RAG_ROOT),
    )
    m = re.search(rf"{re.escape(COLLECTION)}\s*\((\d+) chunks\)", result.stdout)
    if not m:
        raise ValueError(f"rag-cli list_collections output has no entry for {COLLECTION}: {result.stdout[:300]}")
    return md_count, int(m.group(1))


def build_summary(
    new_posts: list[dict],
    raw_posts: list[dict],
    id_drops: int,
    hash_drops: int,
    f4a_drops: int,
    index_duration: float,
    skip_index: bool,
    query: str,
    subreddits: list[str],
    new_chunks: int = 0,
    total_mds: int = 0,
    total_chunks: int = 0,
    sort_by: str = "relevance",
) -> str:
    if skip_index:
        return (
            f"Wrote {len(new_posts)} new post MDs "
            f"({len(raw_posts) - len(new_posts)} skipped: "
            f"{id_drops} post_id duplicates, "
            f"{hash_drops} title-hash duplicates; "
            f"{f4a_drops} intra-batch F4A crossposts). "
            f"Indexing skipped (--skip-index).\n\n"
            f"Run details:\n"
            f"- Query: {query}\n"
            f"- Subreddits ({len(subreddits)}): {', '.join(subreddits)}\n"
            f"- Sort: {sort_by}\n"
            f"- Duration: {index_duration}s"
        )
    return (
        f"Indexed {len(new_posts)} new posts "
        f"({len(raw_posts) - len(new_posts)} skipped: "
        f"{id_drops} post_id duplicates, "
        f"{hash_drops} title-hash duplicates against prior collection; "
        f"{f4a_drops} intra-batch F4A crossposts).\n"
        f"Collection now: {total_mds} MDs, {total_chunks} chunks total.\n\n"
        f"Run details:\n"
        f"- Query: {query}\n"
        f"- Subreddits ({len(subreddits)}): {', '.join(subreddits)}\n"
        f"- Sort: {sort_by}\n"
        f"- Indexing duration: {index_duration}s\n"
        f"- New chunks added this run: {new_chunks}"
    )
