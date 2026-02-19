# Crosspost Research for Reddit-4ag (SPAM-Deduplizierung)

## Tool Call

```
search_posts(query="DeepSeek R1 release", sort_by="relevance", limit=25, time_filter="year")
search_posts(query="Llama 4 open source release", sort_by="relevance", limit=25, time_filter="year")
```

## Crosspost Example 1: "How my open-source project ACCIDENTALLY went viral"

**Author:** u/Every_Chicken_1293
**Same author, same title, near-identical text body across 3 subreddits.**

| Subreddit | Post ID | Score | Comments |
|-----------|---------|-------|----------|
| r/ClaudeAI | `1q4tj8z` | 387 | 62 |
| r/LLMDevs | `1q4thym` | 48 | 8 |
| r/Python | `1q4tg3f` | 0 | 4 |

**What's duplicated:**
- Title: identical
- Text body: identical (all start with "Original post: [here]... Six months ago, I published a weird weekend experiment where I stored text embeddings inside video frames.")
- Author: identical
- Only difference: subreddit, score, comment count

## Crosspost Example 2: "DeepSeek R1-0528 locally"

**Author:** u/yoracale (3 of 4 posts)
**Same author, same content, slightly different titles across 3 subreddits.**

| Subreddit | Post ID | Score | Title Variation |
|-----------|---------|-------|-----------------|
| r/LocalLLM | `1kz6tl1` | 781 | "You can now run DeepSeek-R1-0528 on your local device! (20GB RAM min.)" |
| r/selfhosted | `1kz6lzy` | 464 | "You can now run DeepSeek R1-v2 on your local device!" |
| r/DeepSeek | `1kz78vv` | 515 | "You can now run the full DeepSeek-R1-0528 model locally!" |
| r/singularity | `1kz6qku` | 383 | Same as r/LocalLLM (different author: u/danielhanchen) |

**What's duplicated:**
- Text body: nearly identical (same content, minor wording tweaks per subreddit)
- Author: same (u/yoracale) for 3 of 4
- r/singularity post by different author but same content (co-promotion or copy)

## Deduplication Signals

From these examples, reliable dedup signals are:

1. **Exact title match** (Example 1) — strongest signal
2. **Same author + similar title** (Example 2) — strong signal
3. **Same URL field** — if posts link to same external URL
4. **`crosspost_parent`** field — Reddit API provides this for native crossposts (not verified via curl yet)

## API Findings (RAG Search)

Reddit API has a dedicated endpoint: **`GET /duplicates/{article}`**
- Returns all submissions with the same URL
- `crossposts_only=true` parameter for native crossposts only
- Standard listing endpoint (paginierbar, max 100)
- Source: Reddit_Endpoints.md, Chunk 39-40

**Decision:** Client-side dedup in `format_posts()` statt `/duplicates/` Endpoint.
- Kein N+1 API-Call overhead
- Deckt Title-basierte Self-Post Duplikate ab (wie Example 1)
- `/duplicates/` nur URL-basiert, verpasst Self-Posts
