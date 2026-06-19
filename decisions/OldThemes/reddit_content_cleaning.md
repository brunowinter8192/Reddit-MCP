# Reddit Content Cleaning — Assessment

Process doc for the corpus-cleaning decisions: Task A (comment noise filter) + Task B (chrome-link strip). Crystallized IST → `decisions/retrieval02_comment_tree.md` (comment filter), `decisions/retrieval01_post_search.md` (chrome strip). This file = the investigation + evidence that produced them.

## Trigger

Assessment: should reddit cleanup be refined given the actual corpus, compared to gh-cli (`strip_generic_noise`) and searxng (web/PDF shape cleaning)? Before: reddit-cli did ZERO noise cleaning — only `.strip()` on selftext + comment body (`render_posts.py`). Metadata-reduction (title-only body, design-v3) is a format choice, not cleaning.

## Corpus scan (115 posts, 19 subreddits, ~2.2 MB · `rag-cli/data/documents/reddit-cli-posts`)

| Pattern | files | occ | verdict |
|---|---|---|---|
| `[deleted]` body | 33 | 85 | drop (Task A) |
| `[removed]` body | 13 | 28 | drop (Task A) |
| AutoModerator | 6 | 7 | drop (Task A) |
| bot disclaimer ("performed automatically") | 6 | 14 | drop (Task A) |
| markdown link `[t](url)` | 76 | 821 | mixed — see link classes |
| bare URL | 94 | 1018 | keep (content) |
| HTML `<img>` | 0 | 0 | n/a |
| markdown image | 1 | 2 | n/a (irrelevant for reddit selftext) |
| no-space run ≥1000 | 0 | 0 (max 314) | n/a |
| quote `^>` | 11 | 104 | content-ish, left |
| edit/update marker | 20 | 23 | content, left |

gh-cli's generic cleaner (images, no-space-runs ≥1000) is largely IRRELEVANT to reddit: 0 HTML img, 1 markdown img, 0 runs ≥1000. searxng = web-chrome / OCR domain, N/A. The real reddit noise = deleted/removed bodies + bot comments + UI-chrome links.

## Link classification (830 markdown links)

| class | count | files | action |
|---|---|---|---|
| user_link (`/user/`,`/u/`) | 26 | 3 | strip whole (anchors all usernames) |
| comment_permalink (`/comment/`) | 25 | 4 | 21 timestamp → strip; 4 real-text → collapse |
| bot_contact (`/message/compose`) | 8 | 6 | removed via Task A bot filter |
| reddit_post_link (`/comments/<id>`) | 26 | 12 | KEEP — anchors are content (`**Two Sigma Hedge Fund Scandal**`) |
| external | 710 | 70 | KEEP |

Chrome concentrated in ONE file: `algotrading__1q67z33.md` (pasted rendered thread) = 44 chrome links (23 user + 21 ts).

**Critical safety property:** post links are `/comments/<id>` (plural "comments"); comment permalinks are `/comments/.../comment/<id>` (singular "comment/"). `/comment/` is NOT a substring of `/comments/` (next char is "s", not "/") → a regex anchored on `/comment/` never touches post links.

## Task A — comment noise filter (DONE)

Code: `_is_noise()` in `render_comments_md` (`render_posts.py`), filters the candidate pool BEFORE the top-10-by-score pick.
- Drop: `author == "AutoModerator"` | `body in ("[deleted]","[removed]")` | body has `"i am a bot"`/`"performed automatically"`.
- **Body-not-author nuance:** a `[deleted]`-author with a surviving body (deleted account, comment text intact) is KEPT — discrimination is on body, not author.
- **Backfill:** pool = full fetched tree (`fetch_post_comments_md`: `limit=1000`, all `t1` flattened by `walk_comments`); filtering before `[:10]` → next-best real comments fill the freed slots. Verified by unit test: 5 noise comments at scores 9995–9999 filtered out → 10 real comments (scores 300–500) backfill all slots. All-noise input → `""` (guard after filter).
- Selftext `[deleted]`/`[removed]` already neutralized at fetch (`fetch_all_subs`, `fetch_posts.py`) → Task A is comment-only; `build_markdown` untouched.
- **Application: future runs only** — freed slots cannot be backfilled retroactively without a re-fetch (out of scope).

## Task B — chrome-link strip (DONE)

Code: `strip_reddit_chrome_links()` in `src/reddit/text_cleaning.py`, applied to comment body (`render_comments_md`) + selftext (`build_markdown`). Reclean: `dev/cleanup/A_reclean_corpus.py` (imports the same function, single regex source).
- Rule: user-link → remove whole; comment-permalink + timestamp anchor (`_CHROME_ANCHOR`: `"just now"`, `"N{s,m,h,d,w,mo,y} ago"`, `"edited"`, `"reply"`, `"permalink"`) → remove whole; comment-permalink + real-text anchor → collapse to anchor text (drop URL, keep text); everything else untouched.
- **Applied to render (future) AND the existing 115 MDs** (reclean `--apply` + `rag-cli index --collection reddit-cli-posts`). Backup: `reddit-cli-posts_backup`.
- Reclean result: 5 files changed (26 user removed, 21 ts removed, 4 collapsed); reindex 5 files / 67 chunks re-embedded, 110 skipped (hash-unchanged).
- **Safety verified:** post-reclean user_link=0, comment_permalink=0; external links backup-vs-live 710=710, set-identical, 0 files differ; content anchors survive as bare text ("…a reader shared detailed data showing…").

## Deferred — eval-gated, NOT done

Broad `[text](url) → text` collapse over ALL ~730 content links (external + reddit-post). Would affect the corpus broadly. Needs a before/after RAG-retrieval eval (does dropping URLs help or hurt retrieval) before adoption. Distinct from the chrome strip, which is precise and content-safe.

## Sources

- Corpus scan + link classification: ad-hoc dev scans this session on `rag-cli/data/documents/reddit-cli-posts`.
- Reference cleaners (read, not ported): gh-cli `src/github/text_cleaning.py` (`strip_generic_noise`); searxng-cli `skills/searxng-cli-capture-and-index/SKILL.md` (web shape + PDF class cleaning).
