# 02-Probe — Index 5-per-Sub Run (2026-05-28 17:41)

## Run Configuration

- Query: `claude code workflow tips`
- Subs (4): ClaudeAI, ClaudeCode, Anthropic, claude
- Limit per sub: 5
- RAG Collection: `reddit_posts` (persistent; re-purged each run via `rag-cli delete --collection reddit_posts`)
- Pipeline: `workflow.py index-dir --force` (chunk=2000/overlap=400 prod defaults; dense embeddings only) + `rag-cli search_hybrid` (top_k=12, dense, no reranker)

## Stage Timings

| Stage | Duration |
|---|---|
| Stage 1 fetch (4 API calls + 1s sleep each) | 6.38s |
| Stage 2 write markdown (17 files) | 0.0s |
| Stage 3 index (chunk + embed 69 chunks) | 76.59s |
| Stage 4 search (rag-cli search_hybrid) | 3.89s |
| Stage 5 report | ~0s |

## Fetch & Dedup Stats

- Posts pre-dedup (sum across 4 subs): 20
- Unique post IDs (after ID-dedup): 20
- After F4A title-hash dedup: 17 (3 dropped)

## Indexing Stats

- Files indexed: 17
- Chunks created: 69
- Avg chunks per post: 4.1

## Gold-Post Check

- `1oivjvm` in indexed MDs: YES — r/ClaudeAI / `1oivjvm`

## RAG Search Results (top 12)

| Rank | Score | Document | Post Title |
|---|---|---|---|
| 1 | 0.999898 | ClaudeAI__1sn27yu.md | Claude Code workflow tips after 6 months of daily use (from a senior d |
| 2 | 0.999633 | ClaudeAI__1oivjvm.md | Claude Code is a Beast – Tips from 6 Months of Hardcore Use |
| 3 | 0.999606 | ClaudeAI__1oivjvm.md | Claude Code is a Beast – Tips from 6 Months of Hardcore Use |
| 4 | 0.999573 | ClaudeAI__1tbwwel.md | Claude Code tips for terminal users (from a senior dev) |
| 5 | 0.999441 | ClaudeCode__1s8oqfn.md | /btw Boris Cherny shared 15 new tips to use Claude code |
| 6 | 0.999118 | Anthropic__1mxyc2r.md | How to get the most out of Claude Code on Pro Plan (Guide) |
| 7 | 0.999107 | ClaudeAI__1oivjvm.md | Claude Code is a Beast – Tips from 6 Months of Hardcore Use |
| 8 | 0.999097 | ClaudeAI__1tbwwel.md | Claude Code tips for terminal users (from a senior dev) |
| 9 | 0.998800 | ClaudeAI__1q2c0ne.md | Claude Code creator Boris shares his setup with 13 detailed steps,full |
| 10 | 0.998505 | Anthropic__1sen3gw.md | Anyone else find claude code inconsistent? this helped me |
| 11 | 0.998485 | ClaudeAI__1q2c0ne.md | Claude Code creator Boris shares his setup with 13 detailed steps,full |
| 12 | 0.998087 | ClaudeCode__1s8oqfn.md | /btw Boris Cherny shared 15 new tips to use Claude code |

## Observations

- Score range top-12: 0.998087 – 0.999898
- Avg score: 0.999112
- Gold post `1oivjvm`: rank(s) [2, 3, 7]
- 7 distinct document(s) in top-12 (high diversity)