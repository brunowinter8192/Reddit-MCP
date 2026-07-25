# Keyword Cap + Fallback — Decision Rationale (2026-06-02)

## Pattern Origin

Mirrored from `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/MCP/github/src/github/index_issues.py`:
- `keywords = query.split()[:3]` — hard cap at 3
- Empty check → immediate error return
- `for k in range(len(keywords), 0, -1)` → drop-from-back loop
- `kw_level` records which k produced the first non-zero result

## Why Hard Determinism Over Skill-Text Guidance

The alternative was skill-text-only guidance ("use short queries, 1-3 keywords"). Rejected:
- Agent may stack 4+ keywords from natural query phrasing ("claude code workflow automation tips") → Reddit returns 0 → agent reports "nothing found on Reddit"
- Reddit's per-sub search degrades sharply with keyword count; 4+ keywords frequently return 0 on niche subs even when content exists
- Skill-text guidance is advisory; the fallback is a guaranteed backstop that runs silently inside the wrapper

Hard determinism prevents false "NOT FOUND" reports. The agent never needs to know about the mechanism — skill guidance ("short queries, most important keyword first") produces the right behavior at the agent level, and the wrapper ensures correctness at the API level.

## Shared Helper vs Inline Duplication

GH duplicates the loop in `index_issues.py` and `index_discussions.py` (each file is self-contained). Reddit has exactly two call-sites:
- `search_subreddits_workflow()` in `search_subreddits.py`
- `fetch_all_subs()` in `index_subreddits.py`

Both files already import from `client.py` (constants + auth helpers). A shared `keyword_fallback(query, fetch_fn) -> tuple[list, int]` in `client.py` is DRY without adding a new import dependency. The helper is 8 lines; both call-sites pass a one-line closure over their specific fetch function.

## Two Call-Sites

**`search_subreddits_workflow()` (subreddit discovery):**
- Closure wraps `fetch_subreddit_search()` — extracts children list from the raw dict response
- kw_level==0 (empty query) → error before any API call
- no children after fallback → "No subreddits found for '{keywords[0]}'."

**`fetch_all_subs()` (per-sub post search, inside the loop):**
- Closure wraps `fetch_sub_posts()` — already returns a list
- Fallback runs **independently per subreddit** — a niche sub may need fewer keywords than a busy one; the fallback for r/learnrust does not affect r/rust
- `_sub=sub` default-arg captures current loop value (prevents late-binding closure bug)
- Zero result after full fallback: continues to next sub (no error; just contributes 0 posts)

**`index_subreddits_workflow()` empty-query guard:**
- `query.split()[:3]` empty check at the very top — returns error BEFORE `_mint_token()` (headed Chrome token acquisition). This is the critical placement: starting headed Chrome for an empty query would be expensive and misleading.
