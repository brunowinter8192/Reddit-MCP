# API Payload Probe — 2026-05-26 20:29

## Run Configuration

- Probe-Skript: `dev/api_limits/01_probe_payload.py`
- Run-Date: 2026-05-26 20:29
- Queries (7): 'claude', 'fastapi', 'context window', '/btw', 'machine learning', 'rust async tokio', 'tshirts socks'
- Subreddits (5): claudeai, python, fastapi, rust, rag
- Users (3): spez, AutoModerator, GoldenSwagSage
- Fixed posts: [('claudeai', '1tfjja8'), ('claudeai', '1tob45x')]
- Total calls recorded: 66

## Summary

| Tool | Calls | Avg returned | Max | Min | Avg size (KB) | Avg latency (s) | Crashes |
|---|---|---|---|---|---|---|---|
| search_posts | 7 | 98.6 | 100 | 96 | 50.3 | 2.42 | 0 |
| search_subreddit | 14 | 79.4 | 100 | 0 | 49.4 | 2.1 | 0 |
| search_subreddits | 7 | 0.7 | 3 | 0 | 0.2 | 1.49 | 2 |
| get_hot_posts | 5 | 96.2 | 100 | 82 | 59.5 | 1.86 | 0 |
| get_top_posts | 5 | 86.2 | 100 | 51 | 49.3 | 1.85 | 0 |
| get_rising_posts | 5 | 24 | 25 | 21 | 14.4 | 1.02 | 0 |
| get_new_posts | 5 | 96 | 100 | 81 | 59.5 | 2.11 | 0 |
| get_user_posts | 3 | 37.3 | 94 | 0 | 21.5 | 1.25 | 1 |
| get_user_comments | 3 | 66.7 | 100 | 0 | 29.6 | 1.15 | 1 |
| get_post_comments | 12 | 11.6 | 40 | 0 | 4.4 | 0.99 | 0 |

## Per-Tool Detail

### search_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| q='claude' | 100 | 96 | ✗ | 48697 | 1.91 |  |
| q='fastapi' | 100 | 100 | ✓ | 62316 | 2.28 |  |
| q='context window' | 100 | 100 | ✓ | 57307 | 2.17 |  |
| q='/btw' | 100 | 100 | ✓ | 32789 | 2.16 |  |
| q='machine learning' | 100 | 97 | ✗ | 40446 | 2.66 |  |
| q='rust async tokio' | 100 | 98 | ✗ | 61819 | 2.39 |  |
| q='tshirts socks' | 100 | 99 | ✗ | 56923 | 3.35 |  |

### search_subreddit

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| claudeai/q='claude' | 100 | 100 | ✓ | 56068 | 2.33 |  |
| claudeai/q='fastapi' | 100 | 99 | ✗ | 68660 | 2.34 |  |
| claudeai/q='context window' | 100 | 100 | ✓ | 65272 | 2.55 |  |
| claudeai/q='/btw' | 100 | 100 | ✓ | 61480 | 2.35 |  |
| claudeai/q='machine learning' | 100 | 100 | ✓ | 68340 | 2.75 |  |
| claudeai/q='rust async tokio' | 100 | 28 | ✗ | 19736 | 1.2 |  |
| claudeai/q='tshirts socks' | 100 | 0 | ✗ | 16 | 0.7 | no results |
| python/q='claude' | 100 | 99 | ✗ | 67304 | 2.13 |  |
| python/q='fastapi' | 100 | 100 | ✓ | 65248 | 2.88 |  |
| python/q='context window' | 100 | 100 | ✓ | 65656 | 2.5 |  |
| python/q='/btw' | 100 | 99 | ✗ | 58255 | 2.58 |  |
| python/q='machine learning' | 100 | 98 | ✗ | 54265 | 2.46 |  |
| python/q='rust async tokio' | 100 | 88 | ✗ | 57721 | 1.94 |  |
| python/q='tshirts socks' | 100 | 0 | ✗ | 16 | 0.68 | no results |

### search_subreddits

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| q='claude' | 100 | 0 | ✗ | 0 | 2.46 | CRASH: Traceback (most recent call last):
  File "/Users/brunowinter2000/Documents/ai/Meta/ClaudeCod |
| q='fastapi' | 100 | 0 | ✗ | 21 | 0.76 | no results |
| q='context window' | 100 | 0 | ✗ | 0 | 1.51 | CRASH: Traceback (most recent call last):
  File "/Users/brunowinter2000/Documents/ai/Meta/ClaudeCod |
| q='/btw' | 100 | 0 | ✗ | 21 | 1.56 | no results |
| q='machine learning' | 100 | 0 | ✗ | 21 | 2.61 | no results |
| q='rust async tokio' | 100 | 2 | ✗ | 464 | 0.74 |  |
| q='tshirts socks' | 100 | 3 | ✗ | 857 | 0.81 |  |

### get_hot_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| sub=claudeai | 100 | 100 | ✓ | 63085 | 2.1 |  |
| sub=python | 100 | 82 | ✗ | 53621 | 1.88 | item_re=83 vs header=82 |
| sub=fastapi | 100 | 99 | ✗ | 62771 | 1.89 |  |
| sub=rust | 100 | 100 | ✓ | 58372 | 1.41 |  |
| sub=rag | 100 | 100 | ✓ | 66711 | 2.01 |  |

### get_top_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| sub=claudeai | 100 | 100 | ✓ | 48458 | 1.77 |  |
| sub=python | 100 | 80 | ✗ | 52927 | 1.98 | item_re=81 vs header=80 |
| sub=fastapi | 100 | 51 | ✗ | 30895 | 1.89 |  |
| sub=rust | 100 | 100 | ✓ | 52762 | 1.55 |  |
| sub=rag | 100 | 100 | ✓ | 67268 | 2.05 |  |

### get_rising_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| sub=claudeai | 100 | 25 | ✗ | 14544 | 0.91 |  |
| sub=python | 100 | 21 | ✗ | 13685 | 1.15 |  |
| sub=fastapi | 100 | 24 | ✗ | 14047 | 1.2 |  |
| sub=rust | 100 | 25 | ✗ | 14352 | 0.84 |  |
| sub=rag | 100 | 25 | ✗ | 16912 | 0.99 |  |

### get_new_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| sub=claudeai | 100 | 100 | ✓ | 61960 | 1.73 |  |
| sub=python | 100 | 81 | ✗ | 53256 | 2.13 | item_re=82 vs header=81 |
| sub=fastapi | 100 | 99 | ✗ | 62875 | 2.77 |  |
| sub=rust | 100 | 100 | ✓ | 59539 | 1.75 |  |
| sub=rag | 100 | 100 | ✓ | 66891 | 2.17 |  |

### get_user_posts

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| user=spez | 100 | 18 | ✗ | 10318 | 1.18 |  |
| user=AutoModerator | 100 | 94 | ✗ | 55812 | 1.96 |  |
| user=GoldenSwagSage | 100 | 0 | ✗ | 0 | 0.61 | CRASH: Traceback (most recent call last):
  File "/Users/brunowinter2000/Documents/ai/Meta/ClaudeCod |

### get_user_comments

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| user=spez | 100 | 100 | ✓ | 38751 | 1.31 |  |
| user=AutoModerator | 100 | 100 | ✓ | 52276 | 1.56 |  |
| user=GoldenSwagSage | 100 | 0 | ✗ | 0 | 0.58 | CRASH: Traceback (most recent call last):
  File "/Users/brunowinter2000/Documents/ai/Meta/ClaudeCod |

### get_post_comments

| Input | requested | returned | cap_hit | size (B) | latency (s) | notes |
|---|---|---|---|---|---|---|
| claudeai/1tfjja8/default | 500 | 10 | ✗ | 6616 | 0.87 | post_total=52; returned=10 (MIN_SCORE=3+depth) |
| claudeai/1tfjja8/filter-spam | 500 | 10 | ✗ | 6616 | 0.87 | post_total=52; returned=10 (MIN_SCORE=3+depth) |
| claudeai/1tfjja8/min-length=80 | 500 | 8 | ✗ | 6461 | 0.99 | post_total=52; returned=8 (MIN_SCORE=3+depth) |
| claudeai/1tfjja8/filter-spam+min-length=80 | 500 | 8 | ✗ | 6461 | 0.92 | post_total=52; returned=8 (MIN_SCORE=3+depth) |
| claudeai/1tob45x/default | 500 | 39 | ✗ | 7045 | 1.27 | post_total=223; returned=39 (MIN_SCORE=3+depth) |
| claudeai/1tob45x/filter-spam | 500 | 40 | ✗ | 7173 | 1.41 | post_total=223; returned=40 (MIN_SCORE=3+depth) |
| claudeai/1tob45x/min-length=80 | 500 | 12 | ✗ | 3448 | 1.47 | post_total=223; returned=12 (MIN_SCORE=3+depth) |
| claudeai/1tob45x/filter-spam+min-length=80 | 500 | 12 | ✗ | 3448 | 1.4 | post_total=223; returned=12 (MIN_SCORE=3+depth) |
| rag/1tof84n/default | 500 | 0 | ✗ | 1668 | 0.61 | post_total=2; returned=0 (MIN_SCORE=3+depth) |
| rag/1tof84n/filter-spam | 500 | 0 | ✗ | 1668 | 0.6 | post_total=2; returned=0 (MIN_SCORE=3+depth) |
| rag/1tof84n/min-length=80 | 500 | 0 | ✗ | 1668 | 0.6 | post_total=2; returned=0 (MIN_SCORE=3+depth) |
| rag/1tof84n/filter-spam+min-length=80 | 500 | 0 | ✗ | 1668 | 0.83 | post_total=2; returned=0 (MIN_SCORE=3+depth) |

## Verified Findings

### 1. get_rising_posts — API hard cap at 25

All 5 calls `--limit 100`. Max returned: **25**. All ≤ 25: **True**.

### 2. get_post_comments — MIN_SCORE=3 silent filter

No `--min-score` CLI flag. `MIN_SCORE=3` hardcoded in `get_post_comments.py` — all calls silently drop comments with score < 3.

| Post / variant | API total | returned | delta |
|---|---|---|---|
| claudeai/1tfjja8/default | 52 | 10 | 42 |
| claudeai/1tfjja8/filter-spam | 52 | 10 | 42 |
| claudeai/1tfjja8/min-length=80 | 52 | 8 | 44 |
| claudeai/1tfjja8/filter-spam+min-length=80 | 52 | 8 | 44 |
| claudeai/1tob45x/default | 223 | 39 | 184 |
| claudeai/1tob45x/filter-spam | 223 | 40 | 183 |
| claudeai/1tob45x/min-length=80 | 223 | 12 | 211 |
| claudeai/1tob45x/filter-spam+min-length=80 | 223 | 12 | 211 |
| rag/1tof84n/default | 2 | 0 | 2 |
| rag/1tof84n/filter-spam | 2 | 0 | 2 |
| rag/1tof84n/min-length=80 | 2 | 0 | 2 |
| rag/1tof84n/filter-spam+min-length=80 | 2 | 0 | 2 |

### 3. search_subreddits — TypeError on null subscribers

Crashes: **2/7** queries. Root cause: `f"{s.get('subscribers', 0):,}"` in `format_subreddits()` — Reddit API returns `subscribers: null` for some subreddits; `.get()` default not applied when key is present with null value → `TypeError: unsupported format string ... NoneType`.

Crashing inputs: q='claude', q='context window'

## Implikationen für Meta-Tool Fan-out

1. **Feed payload**: avg 75.6 posts/call. 5 subreddits × 4 listing tools ≈ 1512 posts pre-dedup (rising capped at 25).
2. **Search payload**: avg 98.6 posts per `search_posts --limit 100`.
3. **Rising cap**: always ≤ 25 — do not budget for 100 in fan-out sizing.
4. **search_subreddits blocked**: crashes on subset of queries — exclude or wrap before meta-tool.
5. **Comment retrieval rate**: `num_comments` metadata overstates retrievable comments (MIN_SCORE=3 + depth=5 combined). Use probe returned_count as budget baseline.
