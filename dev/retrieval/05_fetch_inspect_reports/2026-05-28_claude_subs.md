# Reddit Comments API Probe — Claude Subs

## 1. Run Configuration

| Item | Value |
|---|---|
| Endpoint pattern | `GET https://www.reddit.com/r/{sub}/comments/{post_id}.json` |
| Params | `sort=confidence, limit=500, depth=10, raw_json=1` |
| Test set | 35 posts — subs: ClaudeAI, ClaudeCode, Anthropic, claude |
| Sleep between calls | 1s |
| Run timestamp | 2026-05-28T19:18:24.954919 |
| User-Agent | `MCP-Reddit/1.0 (Read-Only)` |

## 2. Per-Post Stats Table

| sub | post_id | t1_total | more_stubs | hidden_est | max_depth | num_comments_api | coverage_% |
|---|---|---|---|---|---|---|---|
| Anthropic | 1mocu53 | 101 | 0 | 0 | 7 | 103 | 98.1 |
| Anthropic | 1mxyc2r | 40 | 0 | 0 | 3 | 41 | 97.6 |
| Anthropic | 1p7olyr | 44 | 0 | 0 | 9 | 46 | 95.7 |
| Anthropic | 1rx99dh | 4 | 0 | 0 | 2 | 5 | 80.0 |
| Anthropic | 1sen3gw | 2 | 0 | 0 | 0 | 2 | 100.0 |
| Anthropic | 1t0hk01 | 1 | 0 | 0 | 0 | 2 | 50.0 |
| Anthropic | 1t29cmf | 11 | 0 | 0 | 1 | 12 | 91.7 |
| Anthropic | 1t37lgj | 2 | 0 | 0 | 0 | 2 | 100.0 |
| Anthropic | 1t46bub | 8 | 0 | 0 | 2 | 8 | 100.0 |
| ClaudeAI | 1oivjvm | 306 | 1 | 0 | 9 | 330 | 92.7 |
| ClaudeAI | 1q2c0ne | 172 | 0 | 0 | 7 | 183 | 94.0 |
| ClaudeAI | 1q3t579 | 437 | 1 | 3 | 4 | 442 | 98.9 |
| ClaudeAI | 1qquxle | 77 | 1 | 0 | 9 | 83 | 92.8 |
| ClaudeAI | 1r70xa9 | 119 | 1 | 2 | 7 | 124 | 96.0 |
| ClaudeAI | 1rsubm0 | 116 | 0 | 0 | 7 | 124 | 93.5 |
| ClaudeAI | 1sn27yu | 129 | 0 | 0 | 5 | 133 | 97.0 |
| ClaudeAI | 1t7zpdz | 43 | 0 | 0 | 3 | 44 | 97.7 |
| ClaudeAI | 1tbwwel | 108 | 0 | 0 | 5 | 109 | 99.1 |
| ClaudeCode | 1qknr1v | 76 | 0 | 0 | 4 | 75 | 101.3 |
| ClaudeCode | 1qxaddx | 57 | 1 | 0 | 9 | 56 | 101.8 |
| ClaudeCode | 1r522qi | 59 | 0 | 0 | 9 | 59 | 100.0 |
| ClaudeCode | 1revj4g | 117 | 0 | 0 | 4 | 119 | 98.3 |
| ClaudeCode | 1rgmd4z | 107 | 0 | 0 | 4 | 107 | 100.0 |
| ClaudeCode | 1rhabpt | 97 | 0 | 0 | 7 | 98 | 99.0 |
| ClaudeCode | 1s2ci4f | 344 | 0 | 0 | 8 | 359 | 95.8 |
| ClaudeCode | 1s6zxkp | 104 | 0 | 0 | 5 | 101 | 103.0 |
| ClaudeCode | 1s8oqfn | 40 | 1 | 0 | 9 | 42 | 95.2 |
| claude | 1sbxzif | 14 | 0 | 0 | 2 | 16 | 87.5 |
| claude | 1sj7hq5 | 18 | 0 | 0 | 5 | 19 | 94.7 |
| claude | 1sl58t0 | 18 | 0 | 0 | 4 | 18 | 100.0 |
| claude | 1slfug5 | 2 | 0 | 0 | 0 | 2 | 100.0 |
| claude | 1spef7j | 114 | 0 | 0 | 4 | 118 | 96.6 |
| claude | 1srtzk4 | 428 | 0 | 0 | 9 | 432 | 99.1 |
| claude | 1tbffci | 12 | 0 | 0 | 5 | 13 | 92.3 |
| claude | 1td388p | 2 | 0 | 0 | 0 | 2 | 100.0 |

## 3. Aggregate Stats

| Metric | Value |
|---|---|
| Total t1 comments fetched | 3329 |
| Total more-stubs | 6 |
| Total hidden estimate | 5 |
| Mean comments/post | 95.1 |
| Median comments/post | 59 |
| Max comments/post | 437 |
| Posts with any more-stubs | 6/35 (17.1%) |
| Coverage min% | 50.0 |
| Coverage max% | 103.0 |
| Coverage median% | 97.7 |

## 4. /api/morechildren Expansion Result

| Item | Value |
|---|---|
| Chosen post | `r/ClaudeAI/1q3t579` |
| Stub child IDs sent | 3 |
| Stub `data.count` field | 3 |
| HTTP status | 200 |
| Latency | 0.31s |
| `morechildren_t1_count` | 3 |
| `morechildren_more_count` | 0 |
| `morechildren_total_things` | 3 |

**Commentary:** Call returned 3 things: 3 real comments (`t1`) and 0 additional more-stubs.
Zero nested more-stubs returned — one morechildren call fully expands this stub.

## 5. Structural Example

Smallest post: `r/Anthropic/1t0hk01` (1 total t1 comments). First 3 top-level t1 items:

### Comment 1

```yaml
id: "ojhua1k"
author: "Stevoman"
score: 1
created_utc: 1777725854.0
body: "LLMs are not sentient, stop asking them questions about themselves. Any answers are 100% hallucinated.\u00a0"
depth: 0
parent_id: "t3_1t0hk01"
link_id: "t3_1t0hk01"
controversiality: 0
gilded: 0
distinguished: None
stickied: False
is_submitter: False
permalink: "/r/Anthropic/comments/1t0hk01/are_they_selectively_releasing_opus_47_in/ojhua1k/"
has_replies: False
reply_count_next_level: 0
```

## 6. Findings

- **One call is NOT sufficient for 6/35 posts** — those posts contain more-stubs hiding an estimated 5 additional comments.
- **Depth distribution is strongly shallow**: 71.6% of all comments sit at depth 0–1; maximum depth seen across all posts is 9.
- **One morechildren call fully expands the tested stub** — returned 3 real comments and 0 nested stubs for this particular case.
- **Comment fields are sufficient for MD indexing**: each `t1` item provides `id`, `author`, `score`, `body`, `created_utc`, `depth`, `parent_id`, `link_id`, `permalink`, `controversiality`, `stickied`, `is_submitter` — all metadata needed for rich comment-as-chunk documents.
- **Coverage range across posts**: min 50.0% / median 97.7% / max 103.0% — posts with high comment counts fall well below 100%, requiring multi-call expansion for complete ingestion.
