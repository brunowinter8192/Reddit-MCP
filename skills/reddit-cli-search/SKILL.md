---
name: reddit-cli-search
description: ""
allowed-tools: Bash
---

# Reddit Research — Skill

## The Pipe

```bash
reddit-cli search_subreddits "topic"                    # 1. discover communities
reddit-cli index_subreddits "query" sub1 sub2 sub3      # 2. index top posts + comments
rag-cli search "query" reddit-cli-posts              # 3. retrieve
```

Run steps 1 → 2 → 3 in order. **Step 1 (`search_subreddits`) is MANDATORY — never skip it, not even when you think you already know the subreddits.** Always discover live first, then pick 3-5 from the actual returned results.

## search_subreddits — discover communities

```bash
reddit-cli search_subreddits "machine learning"
reddit-cli search_subreddits "rust programming" --sort-by activity
```

Returns subreddit names, subscriber counts, and descriptions. Pick 3-5 communities most relevant to the research question and pass them to `index_subreddits`.

**Noisy or no relevant hits → query again with different terms.** Repeat until you have relevant communities before moving on.

| arg | type | default | description |
|---|---|---|---|
| query | str | required | Topic keyword(s) |
| --sort-by | relevance/activity | relevance | Sort order |

## index_subreddits — index posts + comments

```bash
reddit-cli index_subreddits "claude code workflow" ClaudeAI ClaudeCode python
reddit-cli index_subreddits "claude api pricing" ClaudeAI --sort-by hot
```

Fetches posts from each subreddit plus their top comments, writes them to the `reddit-cli-posts` collection.

| arg | type | required | description |
|---|---|---|---|
| query | str | yes | Search terms — most important keyword first |
| subreddits | list | yes | One or more subreddit names without r/ prefix |
| --skip-index | flag | no | Write MDs but skip RAG indexing (for inspection) |
| --sort-by | relevance/hot | no (default relevance) | Search sort mode — see below |

## deep — single-subreddit deep-dive

```bash
reddit-cli deep "rate limiting strategies" learnpython
```

Fetches the 50 most relevant/hot posts for the query within one subreddit and indexes them into `reddit-cli-posts`. Same pipeline as `index_subreddits` (dedup, comments, RAG index, `--sort-by`).

| arg | type | required | description |
|---|---|---|---|
| query | str | yes | Search terms — most important keyword first |
| subreddit | str | yes | One subreddit name without r/ prefix |
| --skip-index | flag | no | Write MDs but skip RAG indexing (for inspection) |
| --sort-by | relevance/hot | no (default relevance) | Search sort mode — see below |

### Choosing `--sort-by`

- **`relevance` (default)** — topics with a stable factual base, where a 3-year-old answer is still correct (language/library semantics, conceptual how-tos, established practices). Highest topical precision: `relevance` finds the tightest keyword matches regardless of age.
- **`hot`** — fast-moving topics where recency IS the quality criterion: consumer electronics, model versions, pricing, tooling. `relevance` ranks a perfect-topic-match from years ago above a report from weeks ago; `hot` weights recency-plus-engagement natively and surfaces the current state instead. The two modes return largely DIFFERENT posts, not a reshuffle of the same set.
- **Caveat — low-traffic subreddits:** with too little engagement to weight on, `hot` degenerates toward pure chronology — thematically unrelated recent posts rise to the top alongside the on-topic ones. Costs precision. In high-traffic subs the effect is strong and clean, with no such noise. Prefer `relevance` in a low-traffic sub unless recency clearly matters more than precision for that query.

## Retrieve — rag-cli search

After indexing completes:

```bash
rag-cli search "claude code workflow tips" reddit-cli-posts
```

Runs dense vector search + cross-encoder reranking over all indexed posts and comments. Use the same or closely related terms as the indexing query.

## Querying

- **Short queries, 1-3 keywords** — most important keyword first.
- **Don't stack 4+ keywords** — pick the 2-3 most distinctive terms.
- **Try synonyms as separate queries**, not combined: `"rate limiting"` then `"API throttling"`, not both at once.
- **When no results:** change abstraction level or try a broader term. After 2-3 reformulations with distinct terms, report NOT FOUND with queries attempted.
