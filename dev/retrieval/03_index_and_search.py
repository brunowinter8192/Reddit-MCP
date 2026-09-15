#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import shutil
import statistics
import subprocess
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

import requests

QUERY = "context window claude code"
SORT_MODES = ["relevance", "hot", "top", "new", "comments"]
LIMIT = 5
COLLECTION = "reddit_meta_probe"

SEARCH_URL = "https://www.reddit.com/search.json"
HEADERS = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}

RAG_ROOT = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG")
RAG_PYTHON = RAG_ROOT / "venv" / "bin" / "python"
RAG_DOC_DIR = RAG_ROOT / "data" / "documents" / COLLECTION
RAG_CLI = Path.home() / ".local" / "bin" / "rag-cli"

REPORT_DIR = Path(__file__).parent / "md"

KEEP_FIELDS = {"id", "subreddit", "title", "selftext", "author", "score",
               "num_comments", "created_utc", "permalink", "url"}

SELFTEXT_BUCKETS = [(0, 0), (1, 200), (201, 500), (501, 1000),
                    (1001, 2000), (2001, 5000), (5001, None)]
BUCKET_LABELS = ["0 (image/link-only)", "1–200", "201–500", "501–1000",
                 "1001–2000", "2001–5000", "5000+"]

GROUND_TRUTH_POST = "1tfjja8"   # canonical context-window post, implicit recall signal


# ORCHESTRATOR

# Emit a timing line to stdout
def _t(label: str, elapsed: float | None = None) -> None:
    if elapsed is None:
        print(f"[TIMING] {label}: start", flush=True)
    else:
        print(f"[TIMING] {label}: done in {elapsed:.2f}s", flush=True)


# Run all 5 stages: fetch → markdown → index → search → report
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    _t("Stage 1 fetch")
    t0 = time.time()
    print(f"=== Stage 1: Fetch ({len(SORT_MODES)} modes, limit={LIMIT}) ===", flush=True)
    posts = stage1_fetch()
    _t("Stage 1 fetch", time.time() - t0)

    _t("Stage 2 write_markdown")
    t0 = time.time()
    print(f"=== Stage 2: Write Markdown ({len(posts)} posts) ===", flush=True)
    tmp_dir = stage2_write_markdown(posts)
    _t("Stage 2 write_markdown", time.time() - t0)

    _t("Stage 3 index")
    t0 = time.time()
    print(f"=== Stage 3: Index into RAG ({COLLECTION}) ===", flush=True)
    idx_stats = stage3_index(tmp_dir)
    _t("Stage 3 index", time.time() - t0)

    _t("Stage 4 search")
    t0 = time.time()
    print(f"=== Stage 4: Search ===", flush=True)
    search_raw = stage4_search()
    results = parse_search_results(search_raw)
    _t("Stage 4 search", time.time() - t0)

    query_slug = re.sub(r"[^\w]", "_", QUERY)[:40]
    report_path = REPORT_DIR / f"03_{datetime.now().strftime('%Y-%m-%d')}_{query_slug}.md"

    _t("Stage 5 report")
    t0 = time.time()
    print(f"=== Stage 5: Report → {report_path} ===", flush=True)
    stage5_report(posts, idx_stats, results, report_path)
    _t("Stage 5 report", time.time() - t0)

    print(f"Done. Report: {report_path}", flush=True)


# FUNCTIONS

# Fetch one sort mode; 1s sleep; return list of raw post dicts
def fetch_one_mode(sort_mode: str) -> list[dict]:
    params = {"q": QUERY, "sort": sort_mode, "limit": LIMIT, "raw_json": 1}
    resp = requests.get(SEARCH_URL, headers=HEADERS, params=params, timeout=15)
    resp.raise_for_status()
    posts = [child["data"] for child in resp.json()["data"]["children"]]
    time.sleep(1)
    return posts


# Fetch all 5 sort modes; dedup by post id; return stripped post dicts
def stage1_fetch() -> list[dict]:
    seen: dict[str, dict] = {}
    for mode in SORT_MODES:
        batch = fetch_one_mode(mode)
        new_count = sum(1 for p in batch if p["id"] not in seen)
        for post in batch:
            if post["id"] not in seen:
                seen[post["id"]] = {k: post.get(k, "") for k in KEEP_FIELDS}
        print(f"  {mode}: {len(batch)} returned, {new_count} new → {len(seen)} unique total",
              flush=True)
    return list(seen.values())


# Render one stripped post as Markdown (selftext verbatim, no truncation)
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
        f"**Score:** {post.get('score', 0)} | **Comments:** {post.get('num_comments', 0)}",
        f"**Created:** {created}",
        f"**Permalink:** https://reddit.com{post.get('permalink', '')}",
        f"**URL:** {post.get('url', '')}",
    ]
    selftext = str(post.get("selftext", "")).strip()
    if selftext:
        lines += ["", "---", "", selftext]
    return "\n".join(lines)


# Write per-post MDs to /tmp/reddit_meta_probe_<ts>/; return the dir path
def stage2_write_markdown(posts: list[dict]) -> Path:
    tmp_dir = Path(f"/tmp/reddit_meta_probe_{int(time.time())}")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for post in posts:
        fname = f"{post['subreddit']}__{post['id']}.md"
        (tmp_dir / fname).write_text(build_markdown(post), encoding="utf-8")
    print(f"  Written {len(posts)} MDs to {tmp_dir}", flush=True)
    return tmp_dir


# Run a subprocess; raise RuntimeError on non-zero unless tolerant=True
def run_subprocess(cmd: list[str], cwd: Path, tolerant: bool = False) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=str(cwd))
    if result.returncode != 0 and not tolerant:
        raise RuntimeError(
            f"Command failed (exit {result.returncode}): {' '.join(str(c) for c in cmd)}\n"
            f"stderr: {result.stderr[:600]}"
        )
    return result.stdout


# Clear RAG state, copy MDs, run index-dir --force; return stats dict
def stage3_index(tmp_dir: Path) -> dict:
    RAG_DOC_DIR.mkdir(parents=True, exist_ok=True)
    # Delete existing collection — tolerant, may not exist on first run
    del_out = run_subprocess(
        [str(RAG_CLI), "delete", "--collection", COLLECTION],
        cwd=RAG_ROOT, tolerant=True,
    )
    print(f"  rag-cli delete: {del_out.strip() or '(no output)'}", flush=True)
    # Remove old MDs from target dir
    for f in RAG_DOC_DIR.glob("*.md"):
        f.unlink()
    # Copy new MDs
    md_files = list(tmp_dir.glob("*.md"))
    for f in md_files:
        shutil.copy(f, RAG_DOC_DIR / f.name)
    print(f"  Copied {len(md_files)} MDs to {RAG_DOC_DIR}", flush=True)
    # Index — --force bypasses indexed_files hash-skip after delete
    t0 = time.time()
    stdout = run_subprocess(
        [str(RAG_PYTHON), "workflow.py", "index-dir",
         "--input", f"data/documents/{COLLECTION}", "--force"],
        cwd=RAG_ROOT,
    )
    duration = round(time.time() - t0, 1)
    print(stdout.strip(), flush=True)
    chunks = parse_index_stats(stdout)
    print(f"  Duration: {duration}s → {chunks} chunks total", flush=True)
    return {"duration_s": duration, "chunks": chunks, "files": len(md_files)}


# Parse total chunk count from workflow.py index-dir stdout
def parse_index_stats(stdout: str) -> int:
    m = re.search(r"Done: \d+ files indexed \((\d+) chunks\)", stdout)
    return int(m.group(1)) if m else 0


# Run rag-cli search_hybrid; return raw stdout
def stage4_search() -> str:
    t0 = time.time()
    stdout = run_subprocess(
        [str(RAG_CLI), "search_hybrid", QUERY, COLLECTION],
        cwd=RAG_ROOT,
    )
    latency = round(time.time() - t0, 2)
    n = stdout.count("--- Result")
    print(f"  {n} results in {latency}s", flush=True)
    return stdout


# Parse rag-cli search_hybrid stdout into structured result list
def parse_search_results(output: str) -> list[dict]:
    pattern = re.compile(
        r"--- Result (\d+) \(score: ([\d.]+)\) ---\n"
        r"Collection: [^\|]+ \| Document: (.+?) \| Chunk: (\d+)\n"
        r"([\s\S]+?)(?=\n--- Result |\Z)"
    )
    results = []
    for m in pattern.finditer(output):
        rank, score, doc, chunk_idx, content = m.groups()
        results.append({
            "rank": int(rank),
            "score": float(score),
            "document": doc.strip(),
            "chunk_index": int(chunk_idx),
            "content": content.strip(),
        })
    return results


# Count posts per selftext length bucket
def selftext_distribution(posts: list[dict]) -> list[int]:
    counts = [0] * len(SELFTEXT_BUCKETS)
    for post in posts:
        n = len(str(post.get("selftext", "")).strip())
        for i, (lo, hi) in enumerate(SELFTEXT_BUCKETS):
            if (hi is None and n >= lo) or (hi is not None and lo <= n <= hi):
                counts[i] += 1
                break
    return counts


# Parse "{sub}__{post_id}.md" document name into (sub, post_id)
def doc_to_ids(doc: str) -> tuple[str, str]:
    stem = doc.replace(".md", "")
    parts = stem.split("__", 1)
    return (parts[0], parts[1]) if len(parts) == 2 else ("?", stem)


# Group results by post_id for the coverage table
def group_results_by_post(results: list[dict]) -> dict[str, list[dict]]:
    post_chunks: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        stem = r["document"].replace(".md", "")
        parts = stem.split("__", 1)
        pid = parts[1] if len(parts) == 2 else stem
        post_chunks[pid].append(r)
    return post_chunks


def build_config_and_stats_lines(posts: list[dict], idx_stats: dict, now: str) -> list[str]:
    dist = selftext_distribution(posts)
    nonempty_count = sum(
        1 for p in posts if str(p.get("selftext", "")).strip()
    )
    total_selftext_bytes = sum(
        len(str(p.get("selftext", "")).encode("utf-8")) for p in posts
    )
    total_md_bytes = sum(
        len(build_markdown(p).encode("utf-8")) for p in posts
    )

    lines: list[str] = [
        f"# Meta-Tool Probe — Index + Search Run ({now})", "",
        "## Run Configuration", "",
        f"- Query: `{QUERY}`",
        f"- Sort modes (5): {', '.join(SORT_MODES)}",
        f"- Limit per call: {LIMIT}",
        f"- RAG Collection: `{COLLECTION}` (ephemeral; re-purged each run via"
        f" `rag-cli delete --collection {COLLECTION}`)",
        "- Pipeline: `workflow.py index-dir --force` (chunk=2000/overlap=400 prod defaults;"
        " dense embeddings only; sparse_embedding column stays NULL; matches prod"
        " search_hybrid which is dense+rerank-only, no splade read)"
        f" + `rag-cli search_hybrid` (top_k=12, dense, no reranker)", "",
        "## Fetch Stats", "",
        f"- Calls: {len(SORT_MODES)}",
        f"- Posts post-dedup (unique): {len(posts)}",
        f"- Posts with non-empty selftext: {nonempty_count}",
        "- Selftext length distribution:",
    ]
    for label, count in zip(BUCKET_LABELS, dist):
        lines.append(f"  - {label}: {count} posts")
    lines += [
        f"- Total raw selftext bytes: {total_selftext_bytes:,}",
        f"- Total markdown bytes (incl. headers): {total_md_bytes:,}", "",
        "## Indexing Stats", "",
        f"- Indexing duration: {idx_stats['duration_s']}s",
        f"- Files indexed: {idx_stats['files']}",
        f"- Chunks created: {idx_stats['chunks']}",
        f"- Avg chunks per post: {round(idx_stats['chunks'] / max(idx_stats['files'], 1), 1)}",
        "", "## RAG Search Results (top 12)", "",
    ]
    return lines


def build_search_results_lines(results: list[dict], post_lookup: dict) -> list[str]:
    lines: list[str] = []
    for r in results:
        sub, pid = doc_to_ids(r["document"])
        post = post_lookup.get(pid, {})
        title = post.get("title", "?")
        pscore = post.get("score", "?")
        comments = post.get("num_comments", "?")
        permalink = post.get("permalink", "")
        content_quoted = r["content"].replace("\n", "\n> ")
        lines += [
            f"### Result {r['rank']} — score={r['score']}",
            f"**Source Post:** r/{sub} | {pid} | \"{title}\" | Score={pscore} Comments={comments}",
            f"**Permalink:** https://reddit.com{permalink}",
            f"**Chunk Index:** {r['chunk_index']}",
            "**Content:**",
            f"> {content_quoted}",
            "",
        ]
    return lines


def build_coverage_lines(post_chunks: dict[str, list[dict]], post_lookup: dict, results: list[dict]) -> list[str]:
    distinct = len(post_chunks)
    lines: list[str] = [f"*{len(results)} results from {distinct} distinct post(s)*"]
    lines += [
        "", "## Distinct Post Coverage", "",
        "| Post (subreddit / id) | Chunks in top-12 | Min rank |",
        "|---|---|---|",
    ]
    coverage = sorted(post_chunks.items(), key=lambda kv: min(r["rank"] for r in kv[1]))
    for pid, chunks in coverage:
        post = post_lookup.get(pid, {})
        sub = post.get("subreddit", "?")
        min_rank = min(r["rank"] for r in chunks)
        lines.append(f"| r/{sub} / {pid} | {len(chunks)} | {min_rank} |")
    return lines


def build_observations_lines(results: list[dict], distinct: int) -> list[str]:
    lines: list[str] = ["", "## Observations", ""]
    if results:
        scores = [r["score"] for r in results]
        lines.append(f"- Score range top-12: {min(scores):.6f} – {max(scores):.6f}")
        lines.append(
            f"- {distinct} distinct post(s) in top-12 "
            f"({'high diversity' if distinct >= 8 else 'low diversity — few posts dominate chunks'})"
        )
        gt_hits = [r for r in results if GROUND_TRUTH_POST in r["document"]]
        if gt_hits:
            lines.append(
                f"- Implicit ground-truth post `{GROUND_TRUTH_POST}` (canonical context-window post): "
                f"appears at rank(s) {[r['rank'] for r in gt_hits]} ✓"
            )
        else:
            lines.append(
                f"- Implicit ground-truth post `{GROUND_TRUTH_POST}` NOT in top-12"
                " — potential recall signal"
            )
        avg_score = round(statistics.mean(scores), 6)
        lines.append(f"- Avg score: {avg_score}")
    return lines


# Build and write the full probe report
def stage5_report(
    posts: list[dict], idx_stats: dict, results: list[dict], path: Path
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    post_lookup = {p["id"]: p for p in posts}
    post_chunks = group_results_by_post(results)

    lines: list[str] = []
    lines += build_config_and_stats_lines(posts, idx_stats, now)
    lines += build_search_results_lines(results, post_lookup)
    lines += build_coverage_lines(post_chunks, post_lookup, results)
    lines += build_observations_lines(results, len(post_chunks))

    path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
