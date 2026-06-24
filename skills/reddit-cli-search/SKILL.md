---
name: reddit-cli-search
description: "Reddit community research via the drilldown pipe (search_subreddits → index_subreddits → rag-cli search_hybrid). Use when the user asks to find Reddit communities for a topic ('finde subreddits zu X'), index and search Reddit posts and comments ('was sagt reddit zu Y', 'index reddit posts über Z'), or retrieve indexed community knowledge. Do NOT use for: posting to Reddit, reading individual posts by ID, or user profile lookups."
allowed-tools: Bash
---

# Reddit Research — Skill

## The Pipe

```bash
reddit-cli search_subreddits "topic"                    # 1. discover communities
reddit-cli index_subreddits "query" sub1 sub2 sub3      # 2. index top posts + comments
rag-cli search_hybrid "query" reddit-cli-posts              # 3. retrieve
```

Run steps 1 → 2 → 3 in order. **Step 1 (`search_subreddits`) is MANDATORY — never skip it, not even when you think you already know the subreddits.** Always discover live first, then pick 3-5 from the actual returned results.

## search_subreddits — discover communities

```bash
reddit-cli search_subreddits "machine learning"
reddit-cli search_subreddits "rust programming" --sort-by activity
```

Returns subreddit names, subscriber counts, and descriptions. Pick 3-5 communities most relevant to the research question and pass them to `index_subreddits`.

**Noisy or no relevant hits → query again with different terms.** The global search is noisy; a reformulated query surfaces different subs. Repeat until you have relevant communities before moving on.

| arg | type | default | description |
|---|---|---|---|
| query | str | required | Topic keyword(s) |
| --sort-by | relevance/activity | relevance | Sort order |

## index_subreddits — index posts + comments

```bash
reddit-cli index_subreddits "claude code workflow" ClaudeAI ClaudeCode python
```

Fetches the most relevant posts from each subreddit plus their top comments, writes them to the `reddit-cli-posts` collection.

| arg | type | required | description |
|---|---|---|---|
| query | str | yes | Search terms — most important keyword first |
| subreddits | list | yes | One or more subreddit names without r/ prefix |
| --skip-index | flag | no | Write MDs but skip RAG indexing (for inspection) |

## deep — single-subreddit deep-dive

```bash
reddit-cli deep "rate limiting strategies" learnpython
```

Fetches the 50 most relevant posts for the query within one subreddit and indexes them into `reddit-cli-posts`. Same pipeline as `index_subreddits` (dedup, comments, RAG index).

| arg | type | required | description |
|---|---|---|---|
| query | str | yes | Search terms — most important keyword first |
| subreddit | str | yes | One subreddit name without r/ prefix |
| --skip-index | flag | no | Write MDs but skip RAG indexing (for inspection) |

## Retrieve — rag-cli search_hybrid

After indexing completes:

```bash
rag-cli search_hybrid "claude code workflow tips" reddit-cli-posts
```

Runs hybrid vector + keyword search over all indexed posts and comments. Use the same or closely related terms as the indexing query.

## Querying

- **Short queries, 1-3 keywords** — most important keyword first.
- **Don't stack 4+ keywords** — pick the 2-3 most distinctive terms.
- **Try synonyms as separate queries**, not combined: `"rate limiting"` then `"API throttling"`, not both at once.
- **When no results:** change abstraction level or try a broader term. After 2-3 reformulations with distinct terms, report NOT FOUND with queries attempted.
