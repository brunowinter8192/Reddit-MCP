# INFRASTRUCTURE
"""
Reclean existing corpus MDs: strip reddit UI chrome links in place.
Loads strip_reddit_chrome_links from src/reddit/text_cleaning.py (single source of truth,
no regex duplication) via importlib path-load to satisfy dev/ isolation convention.

Usage (from reddit-cli repo root):
  # dry-run (default) — report changes without writing:
  .venv/bin/python dev/retrieval/A_reclean_corpus.py

  # apply — back up corpus dir then overwrite changed files:
  .venv/bin/python dev/retrieval/A_reclean_corpus.py --apply

Flags:
  --apply       Write changes to disk (backs up corpus dir first)
  --corpus DIR  Override default corpus path
"""
import argparse
import importlib.util
import re
import shutil
from pathlib import Path

# Load strip_reddit_chrome_links from src/reddit/text_cleaning.py by path
# (avoids from-src import while keeping single regex source of truth)
_ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location(
    "text_cleaning", _ROOT / "src" / "reddit" / "text_cleaning.py"
)
_tc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_tc)

strip_reddit_chrome_links = _tc.strip_reddit_chrome_links
_USER_LINK         = _tc._USER_LINK
_COMMENT_PERMALINK = _tc._COMMENT_PERMALINK
_CHROME_ANCHOR     = _tc._CHROME_ANCHOR

DEFAULT_CORPUS = Path("/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/rag-cli/data/documents/reddit-cli-posts")


# FUNCTIONS

# Count each removal/collapse type for one file's before text
def _count_changes(before: str) -> dict:
    user_removed = len(_USER_LINK.findall(before))
    ts_removed = sum(
        1 for m in _COMMENT_PERMALINK.finditer(before)
        if _CHROME_ANCHOR.match(m.group(1).strip())
    )
    collapsed = sum(
        1 for m in _COMMENT_PERMALINK.finditer(before)
        if not _CHROME_ANCHOR.match(m.group(1).strip())
    )
    return {"user": user_removed, "ts": ts_removed, "collapsed": collapsed}


# Scan corpus dir, return list of changed-file dicts
def _scan_corpus(corpus_dir: Path) -> list[dict]:
    results = []
    for path in sorted(corpus_dir.glob("*.md")):
        original = path.read_text(encoding="utf-8")
        cleaned = strip_reddit_chrome_links(original)
        if cleaned != original:
            results.append({
                "path": path,
                "original": original,
                "cleaned": cleaned,
                "counts": _count_changes(original),
            })
    return results


# Print first differing line as before/after sample
def _print_sample(entry: dict) -> None:
    for o, c in zip(entry["original"].splitlines(), entry["cleaned"].splitlines()):
        if o != c:
            print(f"  BEFORE: {o[:130]}")
            print(f"  AFTER:  {c[:130]}")
            break


# Safety: confirm external links and reddit-POST links (no /comment/) are unchanged
def _safety_check_all(changed: list[dict]) -> dict:
    ext_pat  = re.compile(r'\[[^\]]*\]\((?!https?://(?:www\.)?reddit\.com)[^)]+\)')
    post_pat = re.compile(r'\[[^\]]*\]\(https?://(?:www\.)?reddit\.com/r/[^)]+/comments/[^)]+\)')
    ext_ok = post_ok = True
    ext_count = post_count = 0
    for e in changed:
        ext_b  = ext_pat.findall(e["original"])
        ext_a  = ext_pat.findall(e["cleaned"])
        post_b = [u for u in post_pat.findall(e["original"]) if "/comment/" not in u]
        post_a = [u for u in post_pat.findall(e["cleaned"])  if "/comment/" not in u]
        if ext_b != ext_a:
            ext_ok = False
        if post_b != post_a:
            post_ok = False
        ext_count  += len(ext_b)
        post_count += len(post_b)
    return {
        "ext_ok": ext_ok, "post_ok": post_ok,
        "ext_count": ext_count, "post_count": post_count,
    }


# Alnum accounting: chars removed are only from stripped/collapsed link patterns
def _alnum_check_all(changed: list[dict]) -> bool:
    ok = True
    for e in changed:
        for o, c in zip(e["original"].splitlines(), e["cleaned"].splitlines()):
            if o == c:
                continue
            removed_alnum = sum(len(re.findall(r'[a-zA-Z0-9]', m.group(0)))
                                for m in _USER_LINK.finditer(o))
            for m in _COMMENT_PERMALINK.finditer(o):
                full = m.group(0)
                anchor = m.group(1)
                removed_alnum += len(re.findall(r'[a-zA-Z0-9]', full))
                if not _CHROME_ANCHOR.match(anchor.strip()):
                    removed_alnum -= len(re.findall(r'[a-zA-Z0-9]', anchor))
            expected = len(re.findall(r'[a-zA-Z0-9]', o)) - removed_alnum
            actual   = len(re.findall(r'[a-zA-Z0-9]', c))
            if expected != actual:
                print(f"  ALNUM MISMATCH {e['path'].name}: expected {expected} got {actual}")
                print(f"    LINE: {o[:100]}")
                ok = False
    return ok


# Run dry-run: scan, print report, return changed list
def run_dry_run(corpus_dir: Path) -> list[dict]:
    changed = _scan_corpus(corpus_dir)

    total_user = sum(e["counts"]["user"] for e in changed)
    total_ts   = sum(e["counts"]["ts"]   for e in changed)
    total_col  = sum(e["counts"]["collapsed"] for e in changed)

    print(f"DRY-RUN — corpus: {corpus_dir}")
    print(f"Files that would change: {len(changed)}")
    print(f"  user-links removed:              {total_user}")
    print(f"  timestamp comment-links removed: {total_ts}")
    print(f"  content-anchor links collapsed:  {total_col}")
    print()
    for e in changed:
        c = e["counts"]
        print(f"  {e['path'].name}  (user={c['user']} ts={c['ts']} collapsed={c['collapsed']})")
    print()

    if changed:
        print("=== Sample (first changed file) ===")
        _print_sample(changed[0])
        print()

    safety = _safety_check_all(changed)
    alnum_ok = _alnum_check_all(changed)
    print("=== Safety ===")
    print(f"  External links unchanged:        {safety['ext_ok']}  (count={safety['ext_count']})")
    print(f"  Reddit-POST links unchanged:     {safety['post_ok']}  (count={safety['post_count']})")
    print(f"  Alnum accounting correct:        {alnum_ok}")

    return changed


# Apply: back up corpus dir, overwrite changed files
def run_apply(corpus_dir: Path, changed: list[dict]) -> None:
    backup_dir = corpus_dir.parent / (corpus_dir.name + "_backup")
    if backup_dir.exists():
        shutil.rmtree(backup_dir)
    shutil.copytree(corpus_dir, backup_dir)
    print(f"Backup created: {backup_dir}")
    for e in changed:
        e["path"].write_text(e["cleaned"], encoding="utf-8")
    print(f"Applied: {len(changed)} files updated.")


# ORCHESTRATOR
def reclean_workflow():
    parser = argparse.ArgumentParser(description="Reclean reddit corpus MDs")
    parser.add_argument("--apply", action="store_true", help="Write changes (backs up corpus first)")
    parser.add_argument("--corpus", default=str(DEFAULT_CORPUS))
    args = parser.parse_args()

    corpus_dir = Path(args.corpus)
    changed = run_dry_run(corpus_dir)

    if args.apply:
        print()
        run_apply(corpus_dir, changed)
    else:
        print()
        print("(dry-run — pass --apply to write changes)")


if __name__ == "__main__":
    reclean_workflow()
