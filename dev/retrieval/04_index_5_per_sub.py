#!/usr/bin/env python3
# INFRASTRUCTURE
import re
import shutil
import statistics
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

QUERY        = "claude code workflow tips"
SUBS         = ["ClaudeAI", "ClaudeCode", "Anthropic", "claude"]
LIMIT        = 5
COLLECTION   = "reddit_posts"
GOLD_POST_ID = "1oivjvm"

API_BASE = "https://www.reddit.com"
HEADERS  = {"User-Agent": "MCP-Reddit/1.0 (Read-Only)"}

RAG_ROOT    = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/RAG")
RAG_PYTHON  = RAG_ROOT / "venv" / "bin" / "python"
RAG_DOC_DIR = RAG_ROOT / "data" / "documents" / COLLECTION
RAG_CLI     = Path.home() / ".local" / "bin" / "rag-cli"

REPORT_DIR = Path(__file__).parent / "md"

KEEP_FIELDS = {"id", "subreddit", "title", "selftext", "author", "score",
               "num_comments", "created_utc", "permalink", "url"}


# ORCHESTRATOR

def main() -> None:
    prepare_report_dir()
    posts, fetch_stats, fetch_s = run_fetch_stage()
    tmp_dir, write_s = run_write_stage(posts)
    idx_stats, index_s = run_index_stage(tmp_dir)
    results, search_s = run_search_stage()
    timings = build_timings(fetch_s, write_s, index_s, search_s)
    report_path = build_report_path()
    run_report_stage(posts, fetch_stats, idx_stats, results, timings, report_path)
    print_done(report_path)


# FUNCTIONS

def prepare_report_dir() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def log_timing(label: str, elapsed: float | None = None) -> None:
    if elapsed is None:
        print(f"[TIMING] {label}: start", flush=True)
    else:
        print(f"[TIMING] {label}: done in {elapsed:.2f}s", flush=True)


def run_fetch_stage() -> tuple[list[dict], dict, float]:
    log_timing("Stage 1 fetch")
    t0 = time.time()
    print(f"=== Stage 1: Fetch ({len(SUBS)} subs, limit={LIMIT} each) ===", flush=True)
    posts, fetch_stats = stage1_fetch()
    seconds = round(time.time() - t0, 2)
    log_timing("Stage 1 fetch", seconds)
    return posts, fetch_stats, seconds


def run_write_stage(posts: list[dict]) -> tuple[Path, float]:
    log_timing("Stage 2 write_markdown")
    t0 = time.time()
    print(f"=== Stage 2: Write Markdown ({len(posts)} posts) ===", flush=True)
    tmp_dir = stage2_write_markdown(posts)
    seconds = round(time.time() - t0, 2)
    log_timing("Stage 2 write_markdown", seconds)
    return tmp_dir, seconds


def run_index_stage(tmp_dir: Path) -> tuple[dict, float]:
    log_timing("Stage 3 index")
    t0 = time.time()
    print(f"=== Stage 3: Index into RAG ({COLLECTION}) ===", flush=True)
    idx_stats = stage3_index(tmp_dir)
    seconds = round(time.time() - t0, 2)
    log_timing("Stage 3 index", seconds)
    return idx_stats, seconds


def run_search_stage() -> tuple[list[dict], float]:
    log_timing("Stage 4 search")
    t0 = time.time()
    print(f"=== Stage 4: Search ===", flush=True)
    search_raw = stage4_search()
    results = parse_search_results(search_raw)
    seconds = round(time.time() - t0, 2)
    log_timing("Stage 4 search", seconds)
    return results, seconds


def build_timings(fetch_s: float, write_s: float, index_s: float, search_s: float) -> dict[str, float]:
    return {"fetch": fetch_s, "md_write": write_s, "index": index_s, "search": search_s}


def build_report_path() -> Path:
    query_slug = re.sub(r"[^\w]", "_", QUERY)[:40]
    return REPORT_DIR / f"04_{datetime.now().strftime('%Y-%m-%d')}_{query_slug}.md"


def run_report_stage(posts: list[dict], fetch_stats: dict, idx_stats: dict, results: list[dict], timings: dict[str, float], report_path: Path) -> None:
    log_timing("Stage 5 report")
    t0 = time.time()
    print(f"=== Stage 5: Report → {report_path} ===", flush=True)
    stage5_report(posts, fetch_stats, idx_stats, results, timings, report_path)
    timings["report"] = round(time.time() - t0, 2)
    log_timing("Stage 5 report", timings["report"])


def fetch_sub_search(sub: str) -> list[dict]:
    url    = f"{API_BASE}/r/{sub}/search.json"
    params = {"q": QUERY, "sort": "relevance", "t": "all",
              "limit": LIMIT, "restrict_sr": "true", "type": "link", "raw_json": 1}
    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
        resp.raise_for_status()
        return [child["data"] for child in resp.json()["data"]["children"]]
    except Exception as exc:
        print(f"  WARNING: r/{sub} fetch failed: {exc}", flush=True)
        return []


def stage1_fetch() -> tuple[list[dict], dict]:
    seen: dict[str, dict] = {}
    pre_dedup_total = 0
    for sub in SUBS:
        raw = fetch_sub_search(sub)
        pre_dedup_total += len(raw)
        new_count = 0
        for post in raw:
            pid = post.get("id", "")
            if pid not in seen:
                selftext = str(post.get("selftext") or "")
                if selftext in ("[removed]", "[deleted]"):
                    selftext = ""
                stripped = {k: post.get(k, "") for k in KEEP_FIELDS}
                stripped["selftext"] = selftext
                seen[pid] = stripped
                new_count += 1
        print(
            f"  r/{sub}: {len(raw)} returned, {new_count} new → {len(seen)} unique IDs total",
            flush=True,
        )
        time.sleep(1)

    posts_by_id = list(seen.values())
    posts_after_f4a, f4a_dropped = dedup_f4a(posts_by_id)

    fetch_stats = {
        "pre_dedup_total":  pre_dedup_total,
        "unique_ids":       len(posts_by_id),
        "unique_after_f4a": len(posts_after_f4a),
        "f4a_dropped":      f4a_dropped,
    }
    print(
        f"  F4A dedup: {len(posts_by_id)} unique IDs → {len(posts_after_f4a)} survivors "
        f"({f4a_dropped} dropped by title-hash)",
        flush=True,
    )
    return posts_after_f4a, fetch_stats


def dedup_f4a(posts: list[dict]) -> tuple[list[dict], int]:
    hash_groups: dict[int, list[dict]] = {}
    for post in posts:
        h = hash(post["title"].lower().strip())
        hash_groups.setdefault(h, []).append(post)
    survivors = []
    dropped   = 0
    for group in hash_groups.values():
        keeper = max(group, key=lambda p: p.get("score") or 0)
        survivors.append(keeper)
        dropped += len(group) - 1
    return survivors, dropped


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


def stage2_write_markdown(posts: list[dict]) -> Path:
    tmp_dir = Path(f"/tmp/reddit_posts_probe_{int(time.time())}")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for post in posts:
        fname = f"{post['subreddit']}__{post['id']}.md"
        (tmp_dir / fname).write_text(build_markdown(post), encoding="utf-8")
    print(f"  Written {len(posts)} MDs to {tmp_dir}", flush=True)
    return tmp_dir


def run_subprocess(cmd: list[str], cwd: Path, tolerant: bool = False) -> str:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=str(cwd))
    if result.returncode != 0 and not tolerant:
        raise RuntimeError(
            f"Command failed (exit {result.returncode}): {' '.join(str(c) for c in cmd)}\n"
            f"stderr: {result.stderr[:600]}"
        )
    return result.stdout


def stage3_index(tmp_dir: Path) -> dict:
    RAG_DOC_DIR.mkdir(parents=True, exist_ok=True)
    del_out = run_subprocess(
        [str(RAG_CLI), "delete", "--collection", COLLECTION],
        cwd=RAG_ROOT, tolerant=True,
    )
    print(f"  rag-cli delete: {del_out.strip() or '(no output)'}", flush=True)
    for f in RAG_DOC_DIR.glob("*.md"):
        f.unlink()
    md_files = list(tmp_dir.glob("*.md"))
    for f in md_files:
        shutil.copy(f, RAG_DOC_DIR / f.name)
    print(f"  Copied {len(md_files)} MDs to {RAG_DOC_DIR}", flush=True)
    stdout = run_subprocess(
        [str(RAG_PYTHON), "workflow.py", "index-dir",
         "--input", f"data/documents/{COLLECTION}", "--force"],
        cwd=RAG_ROOT,
    )
    print(stdout.strip(), flush=True)
    chunks = parse_index_stats(stdout)
    return {"chunks": chunks, "files": len(md_files)}


def parse_index_stats(stdout: str) -> int:
    m = re.search(r"Done: \d+ files indexed \((\d+) chunks\)", stdout)
    return int(m.group(1)) if m else 0


def stage4_search() -> str:
    stdout = run_subprocess(
        [str(RAG_CLI), "search_hybrid", QUERY, COLLECTION],
        cwd=RAG_ROOT,
    )
    n = stdout.count("--- Result")
    print(f"  {n} results returned", flush=True)
    return stdout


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
            "rank":        int(rank),
            "score":       float(score),
            "document":    doc.strip(),
            "chunk_index": int(chunk_idx),
            "content":     content.strip(),
        })
    return results


def doc_to_ids(doc: str) -> tuple[str, str]:
    stem  = doc.replace(".md", "")
    parts = stem.split("__", 1)
    return (parts[0], parts[1]) if len(parts) == 2 else ("?", stem)


def build_config_and_stats_lines(fetch_stats: dict, idx_stats: dict, timings: dict, gold_line: str, now: str) -> list[str]:
    return [
        f"# 02-Probe — Index 5-per-Sub Run ({now})", "",
        "## Run Configuration", "",
        f"- Query: `{QUERY}`",
        f"- Subs ({len(SUBS)}): {', '.join(SUBS)}",
        f"- Limit per sub: {LIMIT}",
        f"- RAG Collection: `{COLLECTION}` (persistent; re-purged each run via"
        f" `rag-cli delete --collection {COLLECTION}`)",
        "- Pipeline: `workflow.py index-dir --force` (chunk=2000/overlap=400 prod defaults;"
        " dense embeddings only) + `rag-cli search_hybrid` (top_k=12, dense, no reranker)",
        "", "## Stage Timings", "",
        "| Stage | Duration |",
        "|---|---|",
        f"| Stage 1 fetch ({len(SUBS)} API calls + 1s sleep each) | {timings['fetch']}s |",
        f"| Stage 2 write markdown ({idx_stats['files']} files) | {timings['md_write']}s |",
        f"| Stage 3 index (chunk + embed {idx_stats['chunks']} chunks) | {timings['index']}s |",
        f"| Stage 4 search (rag-cli search_hybrid) | {timings['search']}s |",
        f"| Stage 5 report | {timings.get('report', '~0')}s |",
        "", "## Fetch & Dedup Stats", "",
        f"- Posts pre-dedup (sum across {len(SUBS)} subs): {fetch_stats['pre_dedup_total']}",
        f"- Unique post IDs (after ID-dedup): {fetch_stats['unique_ids']}",
        f"- After F4A title-hash dedup: {fetch_stats['unique_after_f4a']} "
        f"({fetch_stats['f4a_dropped']} dropped)",
        "", "## Indexing Stats", "",
        f"- Files indexed: {idx_stats['files']}",
        f"- Chunks created: {idx_stats['chunks']}",
        f"- Avg chunks per post: {round(idx_stats['chunks'] / max(idx_stats['files'], 1), 1)}",
        "", "## Gold-Post Check", "",
        f"- `{GOLD_POST_ID}` in indexed MDs: {gold_line}",
        "", "## RAG Search Results (top 12)", "",
        "| Rank | Score | Document | Post Title |",
        "|---|---|---|---|",
    ]


def build_search_results_lines(results: list[dict], post_lookup: dict) -> list[str]:
    lines: list[str] = []
    for r in results:
        sub, pid = doc_to_ids(r["document"])
        post      = post_lookup.get(pid, {})
        title     = (post.get("title") or "?")[:70]
        lines.append(f"| {r['rank']} | {r['score']:.6f} | {r['document']} | {title} |")
    return lines


def build_observations_lines(results: list[dict]) -> list[str]:
    lines: list[str] = []
    if results:
        scores    = [r["score"] for r in results]
        gold_hits = [r for r in results if GOLD_POST_ID in r["document"]]
        gold_rank = f"rank(s) {[r['rank'] for r in gold_hits]}" if gold_hits else "NOT in results"
        lines += [
            "", "## Observations", "",
            f"- Score range top-{len(results)}: {min(scores):.6f} – {max(scores):.6f}",
            f"- Avg score: {round(statistics.mean(scores), 6)}",
            f"- Gold post `{GOLD_POST_ID}`: {gold_rank}",
        ]
        distinct = len({r["document"] for r in results})
        lines.append(
            f"- {distinct} distinct document(s) in top-{len(results)} "
            f"({'high diversity' if distinct >= 6 else 'low diversity — few posts dominate chunks'})"
        )
    return lines


def stage5_report(
    posts: list[dict],
    fetch_stats: dict,
    idx_stats: dict,
    results: list[dict],
    timings: dict[str, float],
    path: Path,
) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    gold_post = next((p for p in posts if p.get("id") == GOLD_POST_ID), None)
    gold_in_mds = gold_post is not None
    gold_line = (
        f"YES — r/{gold_post['subreddit']} / `{GOLD_POST_ID}`"
        if gold_in_mds
        else f"NO — `{GOLD_POST_ID}` not in fetched set"
    )

    post_lookup = {p["id"]: p for p in posts}

    lines: list[str] = []
    lines += build_config_and_stats_lines(fetch_stats, idx_stats, timings, gold_line, now)
    lines += build_search_results_lines(results, post_lookup)
    lines += build_observations_lines(results)

    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  Gold-post `{GOLD_POST_ID}` in fetched set: {gold_in_mds}", flush=True)


def print_done(report_path: Path) -> None:
    print(f"Done. Report: {report_path}", flush=True)



if __name__ == "__main__":
    main()
