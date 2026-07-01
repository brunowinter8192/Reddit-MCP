# Eyeball Classification Report — Pool-Reduction-Baseline

## Task

Per tuple from `eyeball_test_suite.md`: the 20 top-5 posts (4 subs × 5) from `08_layer4_top5_per_sub_reports/` classified against L1/L2. USEFUL / PARTIAL / GARBAGE. Final question: how many of these 20 would we index in a perfect world.

## Classification Rubric

| Label | Meaning |
|---|---|
| USEFUL | Substantially addresses L1/L2 with content (explanation, data, case study, concrete instructions). Would index. |
| PARTIAL | Tangentially relevant — same topic area but different angle, or substantial but only small overlap. Indexing as "additional context" conceivable, but not core. |
| GARBAGE | Off-topic / meme / pure complaint without diagnosis / pure announcement / image-only / low-effort question without answer. Would NOT index. |

Perfect-World-Index-Count = USEFUL. Conservative. If PARTIAL is included: higher recall, somewhat more noise in the index.

---

## Per-Tuple Classification

### Tuple 1 — "claude code workflow tips"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | U | U | U |
| r/ClaudeCode | P (image) | U | U | U | U |
| r/Anthropic | U | G | P | P | P |
| r/claude | G | P | G | G | P |

**Counts:** USEFUL=11, PARTIAL=5, GARBAGE=4. **Index-Count (perfect world): 11.**

Observation: best tuple of the suite — the "workflow tips" topic is heavily covered in the Claude subs, many long-form posts with real content. Per-sub variation high: r/ClaudeAI/r/ClaudeCode are gold sources, r/claude delivers only off-topic.

---

### Tuple 2 — "best claude code skills"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | P (open-question) | U | G | P | U |
| r/ClaudeCode | U | G (image) | P | G | P |
| r/Anthropic | G | G | P | P | G |
| r/claude | U | U ⭐ | G | U | P |

**Counts:** USEFUL=6, PARTIAL=6, GARBAGE=8. **Index-Count: 6.**

Observation: the skills topic is hype-driven — many "drop your best skills" open threads (low-content), many off-topic "I use X model" posts. Genuine curation posts are rare.

---

### Tuple 3 — "claude code LSP"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | P (plugin guide) | G | P | G | U |
| r/ClaudeCode | U ⭐ | G | G | G | G |
| r/Anthropic | U | G | G | G | G |
| r/claude | G | G | G | P | G |

**Counts:** USEFUL=3, PARTIAL=3, GARBAGE=14. **Index-Count: 3.**

Observation: specific-technical L4 — Reddit delivers few hits. r/ClaudeCode and r/Anthropic R1 are the real hits, the rest is noise (plugin guides, token posts, MCP tools). 70% garbage.

---

### Tuple 4 — "claude code token usage audit"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U | G | U | P | P |
| r/ClaudeCode | U ⭐ | U | P | U | G |
| r/Anthropic | G | P | G | G | G |
| r/claude | P | G | G | G | G |

**Counts:** USEFUL=5, PARTIAL=4, GARBAGE=11. **Index-Count: 5.**

Observation: clear pattern — r/ClaudeCode dominates for technical token/cost analyses. r/Anthropic + r/claude are noise here (off-topic structure posts, general setups).

---

### Tuple 5 — "claude code cache bug"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U | U | G | P | G |
| r/ClaudeCode | U ⭐ | U | U | U | P |
| r/Anthropic | G | U | G | P | G |
| r/claude | U | P | G | G | P |

**Counts:** USEFUL=8, PARTIAL=4, GARBAGE=8. **Index-Count: 8.**

Observation: second-best tuple. Cache bugs are a concrete topic with real forensics posts. r/ClaudeCode has 4/5 USEFUL — the sub is gold for CC internals.

---

### Tuple 6 — "claude code extra usage billing"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | P | P | U | P |
| r/ClaudeCode | P | P | G | P | G |
| r/Anthropic | G | G | G | P | P |
| r/claude | G | P | G | G | G |

**Counts:** USEFUL=2, PARTIAL=7, GARBAGE=11. **Index-Count: 2.**

Observation: worst USEFUL score. Billing problems generate many complaint posts without diagnosis ("100% usage after first prompt!"). The few analytical posts are gold, the rest is frustration venting. PARTIAL-heavy because many "related" cache-bug posts turn up.

---

### Tuple 7 — "claude code cheap model delegate"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | U | U | P |
| r/ClaudeCode | U | P | P | U | G |
| r/Anthropic | G | G | G | G | G |
| r/claude | U | P | G | G | G |

**Counts:** USEFUL=7, PARTIAL=4, GARBAGE=9. **Index-Count: 7.**

Observation: r/Anthropic is completely garbage for this L4 — the sub is more drama/model-news, no technical multi-model setups. r/ClaudeAI dominates with 4/5 USEFUL.

---

### Tuple 8 — "claude code reverse engineering"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | U | P | U | G |
| r/ClaudeCode | P | G | G | U | G |
| r/Anthropic | U | U | U | U | G |
| r/claude | U | U (dup) | U (dup) | G | G |

**Counts:** USEFUL=11, PARTIAL=2, GARBAGE=7. **Index-Count: 11.**

Observation: best tuple together with T1. RE is a concrete and well-documented topic. r/Anthropic surprisingly strong — 4/5 USEFUL (RE guides + skills for Ghidra). Many crosspost duplicates in r/claude.

---

### Tuple 9 — "claude code legacy code reverse" (MISS)

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | G | P | G | G | G |
| r/ClaudeCode | P | G | G | G | G |
| r/Anthropic | G | G | G | G | G |
| r/claude | G | U | G | P | P |

**Counts:** USEFUL=1, PARTIAL=4, GARBAGE=15. **Index-Count: 1.**

Observation: worst tuple, already because the gold post was not found. L4 "legacy code reverse" matches neither the gold post's title nor its body (post 11 uses "30-year-old files" and "bring back to life", not "legacy"). Reddit instead delivers generic "vs" comparisons and off-topic posts. **This tuple's data confirms: L4 wording is the decisive lever — when the word choice does not match, 75% of the pool is garbage.**

Alternative L4 would likely perform better: `claude code rebuild old game`, `claude reconstruct unknown language`, `claude code old codebase migration`.

---

### Tuple 10 — "claude code design judgment"

| Sub | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| r/ClaudeAI | U ⭐ | G | G | P | G |
| r/ClaudeCode | G | P | G | P | U |
| r/Anthropic | U | G | G | G | G |
| r/claude | P | G | G | G | G |

**Counts:** USEFUL=3, PARTIAL=4, GARBAGE=13. **Index-Count: 3.**

Observation: meta-topic (what AI cannot do) is underrepresented in Reddit discourse — many "me vs Claude" posts instead of reflection on judgment. The few usable posts (gold post + Claude design experiences) are isolated.

---

## Summary

| Tuple | L4 | HIT | USEFUL | PARTIAL | GARBAGE | Index-Count (USEFUL) | Index-Count (USEFUL+PARTIAL) |
|---|---|---|---|---|---|---|---|
| 1 | claude code workflow tips | ✅ R1 | 11 | 5 | 4 | **11** | 16 |
| 2 | best claude code skills | ✅ R2 | 6 | 6 | 8 | **6** | 12 |
| 3 | claude code LSP | ✅ R1 | 3 | 3 | 14 | **3** | 6 |
| 4 | claude code token usage audit | ✅ R1 | 5 | 4 | 11 | **5** | 9 |
| 5 | claude code cache bug | ✅ R1 | 8 | 4 | 8 | **8** | 12 |
| 6 | claude code extra usage billing | ✅ R1 | 2 | 7 | 11 | **2** | 9 |
| 7 | claude code cheap model delegate | ✅ R1 | 7 | 4 | 9 | **7** | 11 |
| 8 | claude code reverse engineering | ✅ R1 | 11 | 2 | 7 | **11** | 13 |
| 9 | claude code legacy code reverse | ❌ MISS | 1 | 4 | 15 | **1** | 5 |
| 10 | claude code design judgment | ✅ R1 | 3 | 4 | 13 | **3** | 7 |
| **Total** | | **9 HIT** | **57** | **43** | **100** | **57 (28.5%)** | **100 (50%)** |

**Index-Count range:** 1 to 11 USEFUL posts per 20-post pool. **Median: 5.5.** Default assumption "top-10 per query" fits the majority of tuples — the gold posts would be included, the obvious garbage cases would be excluded.

## Garbage Patterns (classifiable)

From the 100 GARBAGE posts: ~5 clear recurring patterns. If a filter covers these patterns, the pool would become much cleaner:

| Pattern | Share of garbage | Filter signal |
|---|---|---|
| Off-topic but same-sub (model comparisons, plan-change news, Anthropic drama) | ~30% | Title pattern (`\bvs\b`, `vs Codex`, `nerfed`, `mythos`, `cooked`, `dumb`, `dropping`) |
| Pure complaints without diagnosis | ~20% | `upvote_ratio < 0.75` AND title-contains complaint words (`broken`, `scam`, `hit limit`, `gone`) |
| Memes & jokes (image-only posts) | ~15% | Marker `[media: image]` + very short body (< 100 chars) — or `is_self=False` + title as single sentence |
| Tangent topics (different tools, unrelated workflows) | ~20% | Hard to capture with a pattern — semantic reranking (embedding-based) would be the robust lever here |
| Pure announcements (release notes, model launches without analysis) | ~10% | Title startswith `Introducing` OR title contains version pattern (`v\d+\.\d+`, `\d+\.\d+ released`, `dropped`) + score-heavy body |
| Duplicates / crossposts of gold posts | ~5% | Title-hash dedup across the 4 subs (was also one of our open questions from Bead Reddit-e3r) |

## What the Data Says About the Pipeline

**Reddit per-sub relevance is remarkably precise when L4 is formulated cleanly.** 8/10 gold posts at rank 1, the ninth (T2) at rank 2. Reddit's own algorithm does the main job — we primarily need **no** post-reranking heuristic by score/engagement, but primarily **filters** for the garbage patterns above.

**Variation between subs is large and topic-specific.** Per tuple, 1-2 of the 4 subs are gold sources, the other 2-3 are noise. r/ClaudeCode is the most reliable source for CC internals (cache/token/LSP). r/ClaudeAI is broad. r/Anthropic is mostly drama/news (exception T8 RE). r/claude is heterogeneous, often crossposts. → Idea: per-topic sub weights, or simply "all 4 subs but reranking by upvote_ratio + score" as a recall boost.

**MISS tuple (T9) shows: L4 word choice is the central lever.** If L4 does not appear in the title/body of the gold post, Reddit does not find it. Implication for production: user L4 should be LLM-preprocessed into 2-3 wording variants, all run, union is the pool.

**Cross-sub duplicates are real.** T8 had 2 crossposts of the gold post in r/claude (different post_ids, same title). Confirms the open question from Bead Reddit-e3r ("crosspost verification"). Filter via title-hash would help.

## Recommendation for the Next Iteration

1. **Build a reduction heuristic** covering the garbage patterns above (title regex + upvote_ratio + image-only-detect + announcement-pattern). Implement as an optional pre-filter in `08_layer4_top5_per_sub.py` (or a new probe), then measure against the 200-post classification: how much garbage is dropped, how much USEFUL/PARTIAL is retained.

2. **Test L4 wording robustness** — run the alternative L4 from the test suite per tuple, check whether the misses recover (especially T9).

3. **Crosspost dedup** via title-hash in addition to post_id dedup.

4. **Test top-N instead of top-5** — maybe rank 6-10 hides further USEFUL posts that the hard cap at 5 cut off. If so, top-10 or top-15 as production default; if not, top-5 is enough.

5. **Remove or downweight r/Anthropic for token/cache/billing topics** — the sub delivers almost only garbage for these topics. Per-sub quota per topic as an optimization knob.
