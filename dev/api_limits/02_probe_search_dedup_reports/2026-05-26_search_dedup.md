# search_posts Cross-Mode Dedup Probe — 2026-05-26 21:04

## Run Configuration

- Probe-Skript: `dev/api_limits/02_probe_search_dedup.py`
- Run-Date: 2026-05-26 21:04
- Queries (7): 'claude', 'fastapi', 'context window', '/btw', 'machine learning', 'rust async tokio', 'tshirts socks'
- Sort modes (5): relevance, hot, top, new, comments
- Limit per call: 100
- Total calls: 35

## Summary per Query

| Query | rel | hot | top | new | comm | Union | All 5 | % of max 500 |
|---|---|---|---|---|---|---|---|---|
| 'claude' | 96 | 95 | 100 | 92 | 96 | 456 | 0 | 91.2% |
| 'fastapi' | 100 | 94 | 100 | 78 | 99 | 373 | 0 | 74.6% |
| 'context window' | 100 | 98 | 100 | 87 | 100 | 426 | 0 | 85.2% |
| '/btw' | 100 | 98 | 100 | 97 | 100 | 477 | 0 | 95.4% |
| 'machine learning' | 97 | 93 | 100 | 96 | 99 | 437 | 0 | 87.4% |
| 'rust async tokio' | 98 | 98 | 100 | 93 | 100 | 367 | 1 | 73.4% |
| 'tshirts socks' | 99 | 98 | 100 | 97 | 100 | 311 | 1 | 62.2% |

## Cross-Mode Overlap per Query

### 'claude'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 0 |
| relevance | top | 19 |
| relevance | new | 0 |
| relevance | comments | 0 |
| hot | top | 0 |
| hot | new | 2 |
| hot | comments | 0 |
| top | new | 0 |
| top | comments | 2 |
| new | comments | 0 |

Unique per mode: relevance=77 | hot=93 | top=79 | new=90 | comments=94

### 'fastapi'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 5 |
| relevance | top | 11 |
| relevance | new | 0 |
| relevance | comments | 14 |
| hot | top | 2 |
| hot | new | 34 |
| hot | comments | 1 |
| top | new | 0 |
| top | comments | 40 |
| new | comments | 0 |

Unique per mode: relevance=78 | hot=53 | top=56 | new=44 | comments=53

### 'context window'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 1 |
| relevance | top | 9 |
| relevance | new | 0 |
| relevance | comments | 5 |
| hot | top | 0 |
| hot | new | 11 |
| hot | comments | 0 |
| top | new | 0 |
| top | comments | 36 |
| new | comments | 0 |

Unique per mode: relevance=88 | hot=86 | top=58 | new=76 | comments=62

### '/btw'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 0 |
| relevance | top | 6 |
| relevance | new | 0 |
| relevance | comments | 0 |
| hot | top | 0 |
| hot | new | 2 |
| hot | comments | 0 |
| top | new | 0 |
| top | comments | 10 |
| new | comments | 0 |

Unique per mode: relevance=94 | hot=96 | top=84 | new=95 | comments=90

### 'machine learning'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 2 |
| relevance | top | 24 |
| relevance | new | 0 |
| relevance | comments | 1 |
| hot | top | 0 |
| hot | new | 4 |
| hot | comments | 0 |
| top | new | 0 |
| top | comments | 18 |
| new | comments | 0 |

Unique per mode: relevance=71 | hot=87 | top=59 | new=92 | comments=81

### 'rust async tokio'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 3 |
| relevance | top | 10 |
| relevance | new | 2 |
| relevance | comments | 10 |
| hot | top | 6 |
| hot | new | 58 |
| hot | comments | 3 |
| top | new | 1 |
| top | comments | 40 |
| new | comments | 2 |

Unique per mode: relevance=81 | hot=33 | top=52 | new=34 | comments=55

### 'tshirts socks'

| Mode A | Mode B | Shared post IDs |
|---|---|---|
| relevance | hot | 4 |
| relevance | top | 41 |
| relevance | new | 4 |
| relevance | comments | 38 |
| hot | top | 2 |
| hot | new | 80 |
| hot | comments | 1 |
| top | new | 1 |
| top | comments | 51 |
| new | comments | 1 |

Unique per mode: relevance=49 | hot=17 | top=39 | new=17 | comments=43

## Exclusive Contribution per Mode (aggregated across queries)

| Sort mode | Calls returning >0 | Avg unique-to-this-mode | Avg returned | Unique yield % |
|---|---|---|---|---|
| relevance | 7 | 76.9 | 98.6 | 78.0% |
| hot | 7 | 66.4 | 96.3 | 69.0% |
| top | 7 | 61 | 100 | 61.0% |
| new | 7 | 64 | 91.4 | 70.0% |
| comments | 7 | 68.3 | 99.1 | 68.9% |

## Aggregate

| Metric | Value |
|---|---|
| Avg union per query (excl. 0-result) | 406.7 |
| Max union | 477 (query='/btw') |
| Min union (excl. 0-result) | 311 (query='tshirts socks') |
| Queries with 0 results in all modes | 0 (none) |

## Implications for Meta-Tool Fan-out

1. **Avg unique yield per query**: 406.7 posts after dedup across 5 sort modes (18.7% of theoretical 500 are duplicates).
2. **Mode with highest exclusive contribution**: `relevance` (avg 76.9 posts found only in this mode).
3. **Mode with lowest exclusive contribution**: `top` (avg 61 exclusively-unique posts — consider whether it adds enough signal to justify the call).
4. **All-5 intersection**: posts appearing in all sort modes are the most stable/canonical — useful as high-confidence seed set for downstream ranking.
5. **0-result queries**: any query returning 0 across all modes indicates API-level no-match; fan-out budget for those queries should fall back to subreddit-level feed tools.
