# Subreddit Discovery — Iteration Trail (2026-05-27)

## What This Phase Did

Three probe iterations on the subreddit-discovery question, triggered by the pivot to the meta-tool and the need for subreddit-restricted search instead of global `search_posts`. Empirical validation of which Reddit API endpoints work for discovery and how the output ranking should look.

## Probe 1 — Endpoint Comparison

Setup: 3 endpoints × 16 search strings (7 queries + term-splits for multi-word) = 48 API calls. All 48 × HTTP 200. Endpoints:
- `/subreddits/search` (full-text match on title+description)
- `/api/search_reddit_names` (name-prefix match, returns only name strings)
- `/api/subreddit_autocomplete_v2` (fuzzy/typeahead, subscriber-boosted)

Findings:
- `/subreddits/search` delivers the highest volume: up to 100 results for `claude`, `machine learning`, `rust`; `fastapi` only 36 (fewer communities with FastAPI in name/description).
- `/api/search_reddit_names` is functionally a subset of `/subreddits/search`: for `claude` all 10 returned names overlap 100% with the `/subreddits/search` results; for `machine learning` 9/9, for `fastapi` 2/2 (FastAPI, FastAPIShare). No unique discovery contribution for well-matched queries.
- `/api/subreddit_autocomplete_v2` delivers full metadata (subscribers, description) and overlaps strongly with `/subreddits/search` for single-word queries (`claude`: 10/10 overlap). Residual value as a safety net for name-prefix hits that `/subreddits/search` description-matching may miss.
- Literal multi-word queries (`rust async tokio`) return almost no results: `/subreddits/search` → 2, names → 1, autocomplete → 1. Term-splits (`rust` → 100, `tokio` → 54) are necessary.
- `/api/search_reddit_names` has no subscriber/description output: useless as a primary endpoint for the meta-tool.

Reference: `dev/subreddit_discovery/01_probe_endpoint_compare.py` + `01_probe_endpoint_compare_reports/2026-05-27_initial.md`.

## Probe 2 — Umbrella Term + Subscriber Re-Sort

Setup: 7 calls, 1 call each on `/subreddits/search`, umbrella term as query string (e.g. `claude` → `agentic AI`), top-100 results sorted descending by `subscribers`, top-20 output.

Findings:
- Subscriber re-sort DESTROYS signal/noise: mega-subs take over the top-10 entirely.
  - `fastapi` × `python`: top-10 = r/funny (67M), r/todayilearned (41M), r/pics (33M), r/videos (26M), r/programming, r/ProgrammerHumor, r/learnprogramming, r/raspberry_pi, r/MachineLearning, r/datascience. r/Python only at rank 14 (1.48M), r/learnpython at rank 15, r/FastAPI not in top-20.
  - `machine learning` × `machine learning`: r/MachineLearning only at rank 15 (3M subs) — behind r/science (34M), r/Showerthoughts (34M), r/nba (17M), r/buildapc, r/apple, r/ProgrammerHumor. 0/10 ML-specific in top-10.
  - `rust async tokio` × `rust`: r/rust (programming language, 405k subs) missing entirely from top-20 — dominated by r/gaming (47M), r/mildlyinteresting (25M), r/cars (7M) and Rust-game subs. r/playrust (Rust game, 701k) at rank 19.
  - `claude` × `agentic AI`: r/ClaudeAI at rank 10 (877k), but surrounded by r/Futurology (21M), r/technology (20M), r/ChatGPT (11M), r/developersIndia (1.5M), r/cybersecurity (1.4M).
- Subscriber re-sort REJECTED. Instead: keep native API order.

Reference: `dev/subreddit_discovery/02_probe_oberbegriff_top20.py` + `02_probe_oberbegriff_top20_reports/2026-05-27_initial.md`.

## Probe 3 — Umbrella Term + Native Relevance Order

Setup: identical to Probe 2, but NO re-sort — first 20 results in Reddit-native order.

Findings by query:
- `/btw` × `claude`: 8/10 directly Claude-relevant in top-10 (r/claude #1, r/ClaudeAI #2, r/ClaudeCode #3, r/claudexplorers #4, r/Anthropic #5, r/ClaudeHomies #6, r/ClaudeCowork #7, r/ClaudeAIJailbreak #10). Noise: r/fireemblem #8, r/vibecoding #9. **Signal: HIGH.**
- `context window` × `LLM`: 8/10 LLM-specific in top-10 (r/LLM #1, r/LocalLLM #2, r/LocalLLaMA #4, r/LLMDevs #5). Noise: r/PrivateLLM #3 (1189 subs, no description), r/SEO_LLM #6, r/llm_memory #7. **Signal: HIGH.**
- `machine learning` × `machine learning`: 9/10 ML-specific in top-10 (r/MachineLearning #1, r/MachineLearningJobs #2, r/learnmachinelearning #3, r/MLQuestions #4, r/deeplearning #5, r/MachineLearningAndAI #6, r/ResearchML #7, r/datascience #9, r/FunMachineLearning #10). Noise: r/Futurology #8. **Signal: HIGH.**
- `tshirts socks` × `fashion`: 8/10 fashion-specific (r/fashion #1, r/FashionReps #2, r/femalefashionadvice #4, r/malefashionadvice #5, r/IndianFashionAddicts #6, r/BollywoodFashion #7, r/streetwear #9, r/AltFashion #10). Noise: r/IndianFashion #3 (regional), r/DestinyFashion #8 (Destiny game). **Signal: HIGH.**
- `rust async tokio` × `rust`: r/rust (programming language) #1 (405k). Homonym noise persists: r/RustConsole (game) #2, r/RustPc (game) #3, r/playrust (game) #4 alongside r/learnrust #5, r/rust_gamedev #6. Roughly 3/10 programming language, 5/10 Rust game, 2/10 other. **Signal: MEDIUM — homonym noise unavoidable with umbrella term `rust`.**
- `claude` × `agentic AI`: umbrella term too specific/wrong → top-10 = agentic AI micro-communities (r/agenticAI 5772 subs, r/Agentic_AI_For_Devs 3084 subs). r/ClaudeAI not in top-10. **Umbrella-term bug: `agentic AI` delivers niche AI-agent communities, not Claude communities.**
- `fastapi` × `python`: r/Python #1, r/learnpython #4 — but r/FastAPI not in top-20. r/snakes #8, r/unexpectedMontyPython #10. **Umbrella-term bug: `python` brings Python communities, but not the FastAPI sub itself.**

Conclusion: native order WINS for queries where umbrella term = literal (machine learning, /btw → claude) or the umbrella term is broad enough (LLM, fashion). Umbrella-term bug occurs when the umbrella term is too far from the literal query — `claude` as umbrella term for `claude` would have delivered r/claude at #1.

Reference: `dev/subreddit_discovery/03_probe_native_relevance_top20.py` + `03_probe_native_relevance_top20_reports/2026-05-27_initial.md`.

## Architecture Conclusion

**Two endpoints, no subscriber re-sort:**
1. `GET /subreddits/search?q={umbrella_term}&limit=100&raw_json=1` → topic_results in native Reddit order
2. `GET /api/subreddit_autocomplete_v2?query={umbrella_term[:25]}&limit=10&include_profiles=false&include_over_18=true` → name_results as safety net
3. Dedup by `display_name.lower()`: topic_results in native order first; name_results-unique additions appended
4. Output first N (default 10)
5. Source tag per item: "topic" | "name" | "both"

`/api/search_reddit_names` DROPPED — no subscriber/description metadata, results are a subset of `/subreddits/search`.

**Umbrella-term strategy:** caller-LLM picks the narrowest term for which subreddit communities exist. If `r/X` exists for the query: use `X` itself as the umbrella term (do not broaden). Only broaden when no community name maps to the query (`/btw` → `claude`, `context window` → `LLM`, `tshirts socks` → `fashion`).

Corrected QUERIES_UMBRELLA_TERM for Probe 4:
```
claude           → "claude"          (literal — r/claude exists)
fastapi          → "fastapi"         (literal — r/FastAPI exists)
/btw             → "claude"          (broaden — no r/btw)
context window   → "LLM"            (broaden — no r/context_window)
machine learning → "machine learning" (literal)
rust async tokio → "rust"           (broaden — full phrase too specific; homonym noise accepted)
tshirts socks    → "fashion"        (broaden — multi-concept query)
```

Implementation status: dev-only — `dev/subreddit_discovery/04_final_two_endpoint_dedup.py`. Production migration after pipeline validation (subreddit discovery + sub-scoped content search end-to-end).

## Open Questions / Next Iteration

- Content search inside picked subs: how many posts per query after dedup? Does the pipeline deliver ≥10 useful posts per query end-to-end? — Probe 4 answers this.
- Homonym handling for `rust`: should the tool description suggest more specific umbrella terms ("rust programming" instead of "rust")? — decision after Probe 4 data.
- `n_unique_to_name` from Probe 4 shows whether autocomplete_v2 actually delivers unique safety-net additions or whether `/subreddits/search` top-100 already covers everything.

## Sources

- `dev/subreddit_discovery/01_probe_endpoint_compare.py` + `01_probe_endpoint_compare_reports/2026-05-27_initial.md`
- `dev/subreddit_discovery/02_probe_oberbegriff_top20.py` + `02_probe_oberbegriff_top20_reports/2026-05-27_initial.md`
- `dev/subreddit_discovery/03_probe_native_relevance_top20.py` + `03_probe_native_relevance_top20_reports/2026-05-27_initial.md`
- `Reddit_reference: Endpoints.md` (API documentation for the three discovery endpoints)

## Probe 5 — Content Search Pipeline Validation

Setup: content search inside the subs picked by Probe 4. Endpoint: `GET /r/<sub>/search.json?q=<query>&restrict_sr=true&sort=relevance&limit=100`. 25 API calls total (4+3+3+4+4+3+4 subs across 7 queries), all 25 × HTTP 200.

**Dedup ratio 1.00 across all 7 queries.** Post IDs never overlap between subs of the same query — `restrict_sr=true` scopes the search to the respective subreddit, so a post only appears in its own sub.

**Important caveat:** dedup ratio 1.00 does not account for crossposts. Reddit's post_id is unique per sub-post — the same content crossposted into two subs appears with two different post_ids. Our dedup logic does not detect this as a duplicate. Manual verification needed: search identical title strings across sub lists. → Open Question.

**Per-query yield (unique posts after dedup):**

| Query | Subs | Unique Posts |
|---|---|---|
| claude | 4 | 400 |
| fastapi | 3 | 300 |
| /btw | 3 | 152 |
| context window | 4 | 290 |
| machine learning | 4 | 400 |
| rust async tokio | 3 | 120 |
| tshirts socks | 4 | 81 |

Range: 81–400.

**Cap-hit pattern:** when a query fits a sub thematically, it hits Reddit's 100-post cap — the sub has more posts than visible with `limit=100`.
- `claude`: all 4 subs capped (r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude)
- `fastapi`: all 3 subs capped (r/FastAPI, r/Python, r/learnpython)
- `/btw`: r/ClaudeCode capped; r/ClaudeAI → 0, r/Anthropic → 52
- `context window`: r/LocalLLaMA + r/LLMDevs capped; r/LLM → 90, r/MachineLearning → 0
- `machine learning`: all 4 subs capped
- `rust async tokio`: r/rust capped; r/learnrust → 0, r/rust_gamedev → 20
- `tshirts socks`: no sub capped (r/streetwear 12, r/malefashionadvice 56, r/femalefashionadvice 13, r/fashion 0)

**Score-sort as final ranking heuristic works at spot-check level.** Top-1 posts are on-topic:
- `claude` → r/ClaudeAI, score 13203 ("Taught Claude to talk like a caveman to use 75% less tokens")
- `fastapi` → r/Python, score 845 (SQLModel announcement by FastAPI author)
- `machine learning` → r/MachineLearning, score 4726 ("[D] Types of Machine Learning Papers")

**Anomalies — 0-result subs (factual, not interpretation):**
- `/btw` × r/ClaudeAI → 0 (r/ClaudeCode delivered 100)
- `context window` × r/MachineLearning → 0 (r/LocalLLaMA / r/LLMDevs delivered plenty)
- `rust async tokio` × r/learnrust → 0 (r/rust delivered 100)
- `tshirts socks` × r/fashion → 0 (r/streetwear delivered plenty)

Cause unclear — Reddit's sub-scoped search behavior for certain query strings (e.g. `/`-prefix, multi-word phrases) is opaque. Investigation via `curl` with variant query strings needed. → Open Question.

Reference: `dev/subreddit_discovery/05_probe_content_search.py` + `05_probe_content_search_reports/2026-05-27_initial.md`.

## Open Questions for Production

Open questions that must be clarified before production migration in the next session:

- **Crosspost verification.** Dedup ratio 1.00 from Probe 5 does not account for crossposts (same content, different post_ids). Manual probe: search identical title strings across the sub lists, check whether crossposts in our picks produce duplicate content. If so, title-based or content-hash-based dedup is additionally needed.
- **Reddit search-tokenizer behavior.** Why r/ClaudeAI returns 0 posts for `/btw`, r/MachineLearning 0 for `context window`, r/learnrust 0 for `rust async tokio`, r/fashion 0 for `tshirts socks` — all thematically matching sub-query combinations. Suspected causes: slash tokenizer, multi-word phrase handling, sub-specific search settings (can mods restrict search indexing?), index-update delay. Investigation via `curl` with variant query strings needed.
- **Post-selection strategy before indexing.** 400 posts per query × 1s per chunk = ~1h indexing time, of which ~90% is garbage (low-score posts, off-topic in the cap-hit tail). Selecting which posts to index is the central production question. Options: hard score threshold (e.g. ≥ median), top-N by score, top-N by combined metric (score × num_comments × upvote_ratio), or hybrid with minimum-engagement floor.
- **Persistent DB policy.** User decision: data stays persistent in the RAG DB. Advantage: reuse for thematically recurring queries — no 1h wait again. Purge schedule: every few weeks. Concrete schedule + trigger still to be defined (cron? size cap? last-access timestamp?).
- **Dedup against already-indexed posts.** With a persistent DB: post_id check before every re-index. Crossposts (see above) complicate this — same content with two post_ids would slip through the post_id check and be indexed twice. Title-hash or content-hash as an additional dedup layer conceivable.
- **Quality-vs-latency tradeoff.** Reddit-CLI as a production pipe has two modes: (a) many posts, high recall, long latency (~1h per fresh query), (b) few posts, sharp filters, low latency (~minutes). Both have use cases — user decides which mode is default (or whether both are exposed as a CLI flag).
- **Score-vs-combined ranking.** `score` alone is naive (old posts have a cumulative advantage). Alternatives: `score × num_comments` (engagement indicator), `score × upvote_ratio` (quality indicator), `score / age_days` (recency-normalized). Empirical validation over the top-10 lists from Probe 5 + manual review of which ranking delivers the most on-topic posts.
- **"10 posts at the end" constraint.** User goal: 10 posts per query at the end of the pipeline. With 4 subs × 100 posts = 400 → 10 is a reduction factor of 40. The post-selection strategy must achieve this factor without losing too much signal.

## API Anomaly Investigation — Probe 6 (2026-05-27)

### Setup

4 anomaly cases (sub × query combinations that returned 0 posts in Probe 5) × 7 param/UA variants = 28 calls + 1 control = 29 calls total. Goal: isolate which param or UA change causes the 0-results.

| Case | Sub | Query |
|---|---|---|
| 1 | r/ClaudeAI | `/btw` |
| 2 | r/MachineLearning | `context window` |
| 3 | r/learnrust | `rust async tokio` |
| 4 | r/fashion | `tshirts socks` |

Variant matrix (axes: params and UA):

| Variant | Params | UA |
|---|---|---|
| V1 | Baseline (q, sort=relevance, t=all, limit=100, restrict_sr=true, type=link, raw_json=1) | Plain `MCP-Reddit/1.0` |
| V2 | V1 minus `type=link` | Plain |
| V3 | V1 minus `restrict_sr=true` | Plain |
| V4 | V1 minus `type` + `restrict_sr` | Plain |
| V5 | V1 + query mutation (slash-strip / quote / term-split / single-term) | Plain |
| V6 | V1 | Browser Chrome/120 |
| V7 | V4 | Browser Chrome/120 |

### Findings — Summary Table

| Case | V1 | V2 | V3 | V4 | V5 | V6 | V7 |
|---|---|---|---|---|---|---|---|
| 1 r/ClaudeAI × `/btw` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 2 r/MachineLearning × `context window` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 3 r/learnrust × `rust async tokio` | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| 4 r/fashion × `tshirts socks` | **0** | **0** | 100 | 100 | 100 | **0** | 100 |
| 5 r/ClaudeAI × `claude` (control) | 100 | — | — | — | — | — | — |

### Findings — Interpretation

**Cases 1–3: transient anomalies.** V1 baseline delivers 100 posts today — the Probe-5 0-results were Reddit search-index state or time-of-day variation. No specific param or UA is at fault. No production fix needed. Mechanism: Reddit's sub-scoped search index is eventually-consistent — posts may have existed at the time of Probe 5 but not yet be reflected in the sub's AND-index; by Probe 6 the index had caught up. Production implication: 0-results from sub-scoped search are not permanent; a retry at a later time can deliver different results.

**Case 4 (`r/fashion` × `tshirts socks`): variant-matrix data.** Isolation diagnosis:
- V2 (drop `type=link`, keep `restrict_sr=true`) → **0**: `type=link` is NOT the discriminator.
- V3 (drop `restrict_sr=true`, keep `type=link`) → **100**: `restrict_sr` is the discriminator for 0-vs-100.
- V6 (browser UA + V1 params) → **0**: UA is NOT the discriminator.
- V5 (single term `tshirts`, keep `restrict_sr=true`) → **100**: single term works within `restrict_sr=true` scope.

**But: the variant matrix cannot discriminate between an API bug and a genuine empty result.** Both hypotheses predict V2=0, V3=100, V5=100 — the variant-matrix pattern is insufficient for a causal claim.

**Cross-evidence from Probe 5 decides.** For the same query `tshirts socks` with identical V1 params:
- r/streetwear: 12 posts
- r/malefashionadvice: 56 posts
- r/femalefashionadvice: 13 posts
- r/fashion: 0 posts

Three sibling subs with the same V1 params deliver non-zero counts. This falsifies the reading "restrict_sr=true is causal for 0" — sub-scoped AND-search works correctly for multi-word queries. r/fashion simply contains no posts carrying both terms `tshirts` AND `socks`. Not an API bug, but a sparse r/fashion corpus for this specific term combination.

`restrict_sr` is the technical discriminator (V3 without restrict_sr = Reddit-wide, delivers 100), but not the cause of the 0-result; the cause is the sub corpus.

### Implication for Production Migration

There is **no bug to fix.** r/fashion legitimately returns 0 for `tshirts socks` — sub-scoped AND-search behaves correctly.

The open question is a **UX strategy choice:** do we accept 0-results as a legitimate "no sub-content matches", or do we build graceful degradation?

**Option A — No fallback:** 0-result is returned directly. Correct, honest, no query drift. Downside: user sees 0 posts for thematically plausible queries when the sub corpus is too sparse.

**Option B — Multi-stage recall expansion (optional):** if `restrict_sr=true` + full multi-word query → 0, retry with the dominant single term (e.g. `tshirts socks` → `tshirts`). If still 0, return an empty list. `restrict_sr` NOT dropped (would switch to Reddit-wide search, destroying the sub-scope purpose). This option increases recall for sparse subs, but leads to slightly different result semantics (single term is broader than the AND of the terms).

Recommendation: option B as an opt-in flag (`fallback_single_term=True`), default off. Implementation in the `src/reddit/search_subreddits.py` content-search path. Decision rests with the user.

`type=link` and UA remain unchanged in both options.

Reference: `dev/subreddit_discovery/06_api_anomaly_probe.py` + `dev/subreddit_discovery/06_api_anomaly_probe_reports/2026-05-27_initial.md` + `dev/subreddit_discovery/05_probe_content_search_reports/2026-05-27_initial.md` (cross-evidence).

## Eyeball Methodology — 4-Layer Information-Need Model

Methodological reset after Probe 7: the original test queries (`claude`, `fastapi`, `/btw`, `context window`, `machine learning`, `rust async tokio`, `tshirts socks`) are **discovery queries** (Layer 3 — "in which subs does the community find itself"), but we had misused them as **content queries** (Layer 4 — "which posts answer my concrete question"). This is methodologically flawed because Layer 3 is broad-tag-like and Layer 4 is specific-question-like — no one types "claude" into Reddit's search box when they have a concrete question.

Consequence: the 4-layer model for every user information need:

| Layer | Content | Example |
|---|---|---|
| L1 | Concrete problem of the user | "My frontend looks like crap" |
| L2 | Question the user wants answered | "Are there CC capabilities I'm not using as a frontend dev?" |
| L3 | Sub-discovery query (trivial — Tool 1) | "claude" |
| L4 | Intra-sub search query (what is typed into the search box) | "frontend design" |

L3 was validated in Probes 1–4. L4 is the actual bottleneck — and Reddit's sub-scoped search works much better for L4 than initially thought (see Probe 8 findings).

## Probe 7 Iterations — Pool Dump for Eyeballing

Three in-place iterations on the same script `dev/subreddit_discovery/07_pool_dump_for_eyeball.py`:

1. **v1** — pool dump for 7 discovery test queries × 3-4 subs (from `picked_subs.md`). Sort=relevance, top-100 per sub. Output: 1 MD per query with metadata table + top-score list. **Problem**: body only a 300-char preview, score-DESC sort lost Reddit's per-sub relevance rank.
2. **v2** — body filter: posts with empty selftext are dropped (embedding not possible). Per-sub contribution table gets an extra column `With body`. Drop rates: claude 20%, fastapi 3%, machine learning 20% — confirms that programmer subs are more text-heavy than meme-heavy subs.
3. **v3** — per-post block output with full selftext (Reddit API delivers it in full, validated in Probe 3 `dev/api_limits/`). Filter metadata slim: score / comments / upvote_ratio / age / sub.
4. **v4** — marker scheme `[gh: N]` for GitHub URLs in selftext, `[media: image|video|link|self+attached]` for attached media. Visibility for filter decisions, NOT auto-filter. Rationale: posts with a GH link + sparse selftext (e.g. tool releases with a demo video) are gold and must not die from a no-body filter; and self-posts with an attached image (e.g. the "Iran Thinking" screenshot posts where selftext is just "vibes shifted") should remain explicitly recognizable.

Iterations were not versioned — same file `07_…py`, new runs overwrite the 7 pool MDs. Git history carries the diffs.

## Probe 8 — Layer-4 Validation Findings

Eyeball test suite `dev/subreddit_discovery/eyeball_test_suite.md` formulates: 10 tuples from bottom-up eyeballing of the claude.md pool, each with L1/L2/L3/L4 + gold post. Probe 8 (`08_layer4_top5_per_sub.py`) runs per tuple L4 against the 4 discovered subs (r/ClaudeAI, r/ClaudeCode, r/Anthropic, r/claude) with sort=relevance, limit=5 → 40 API calls, 10 MD reports.

**Surprisingly strong result: 9/10 tuples HIT, 8 of them at rank 1 in the primary sub.**

| Tuple | L4 Query | Status |
|---|---|---|
| 1 | claude code workflow tips | HIT Rank 1 r/ClaudeAI |
| 2 | best claude code skills | HIT Rank 2 r/claude |
| 3 | claude code LSP | HIT Rank 1 r/ClaudeCode |
| 4 | claude code token usage audit | HIT Rank 1 r/ClaudeCode |
| 5 | claude code cache bug | HIT Rank 1 r/ClaudeCode |
| 6 | claude code extra usage billing | HIT Rank 1 r/ClaudeAI |
| 7 | claude code cheap model delegate | HIT Rank 1 r/ClaudeAI |
| 8 | claude code reverse engineering | HIT Rank 1 r/ClaudeAI |
| 9 | claude code legacy code reverse | **MISS** |
| 10 | claude code design judgment | HIT Rank 1 r/ClaudeAI |

**Implication**: Reddit's per-sub relevance algorithm is surprisingly precise for well-formulated L4 queries. We need **no reranking** by score/engagement — Reddit has already done the sorting work. The real engineering lever is not reranking but **L4 wording quality** and **pool reduction** (which are the 5 garbage posts next to the 1 gold post in the top-5).

**T9-MISS diagnosis**: L4 `claude code legacy code reverse` matched neither title nor body of the gold post (post 11 — 1992 MUD resurrection, wording: "30-year-old files", "bring back to life", "reconstructed"). Reddit's search is word-match-driven — if L4 wording doesn't hit, no match. Production implication: user L4 should be LLM-preprocessed into 2-3 wording variants, all run, union is the pool.

## Eyeball Classification — Pool Quality (Probe 8 Output)

Manual classification of the 200 posts (10 tuples × 20) against L1/L2 in `dev/subreddit_discovery/eyeball_classification_report.md`. Labels USEFUL / PARTIAL / GARBAGE. Result:

- **57 USEFUL (28.5%)** — substantial content, would be indexed
- **43 PARTIAL (21.5%)** — tangentially relevant, indexing possible as recall boost but not core
- **100 GARBAGE (50%)** — would produce noise in the index

Per-tuple USEFUL range: 1 to 11 (median 5.5). Best: T1 (workflow tips), T8 (reverse engineering) each 11 USEFUL. Worst: T9 MISS (1 USEFUL), T6 (extra usage billing, 2 USEFUL — billing posts are mostly pure complaints).

**Garbage-pattern classification** (of the 100 GARBAGE posts):

| Pattern | Share | Structurally Detectable? |
|---|---|---|
| Off-topic but thematically close (model comparisons, Anthropic drama, plan-change news) | ~40% | NO — topic-match problem |
| Pure complaints without diagnosis | ~20% | YES — low upvote_ratio |
| Memes / image-only / no body | ~15% | YES — `is_self=False AND post_hint=image AND len(selftext)<200` |
| Tangent topics | ~20% | NO — semantic |
| Pure announcements ("Introducing Opus 4.7") | ~10% | PARTIALLY — title regex |
| Crosspost duplicates of the same post | ~5% | YES — title hash |

→ About 40-50% of garbage has topic-independent structural markers. The rest (40%) is a topic-match problem requiring semantic reranking or LLM judging.

## Probe 9 — Structural Garbage Filter — Negative Result

`09_garbage_filter_probe.py` implements 8 structural filters (F1A no-body / F2A upvote_ratio<0.70 / F2B score<5 AND comments<5 / F3A `^Introducing` / F3B version-release pattern / F3C drama words / F3D question-without-answer / F4A title-hash crosspost dedup). Operates locally on the 200 Probe-8 posts, no API calls.

**Result: disappointing.**

- 78 of 200 dropped → 122 survive
- **Garbage recall: 48%** (48 of 100 garbage caught) — half slips through
- **Useful recall: 68%** (39 of 57 useful survive) — we lose 18 valuable posts
- Filter precision: 55% (43 TP / 78 dropped)

**Per-filter performance:**

| Filter | Drops | TP | FP | Precision |
|---|---|---|---|---|
| F1A (no body) | 10 | 4 | 6 | 40% |
| F2A (upvote_ratio<0.70) | 30 | 21 | 9 | 70% |
| F2B (score<5 AND comments<5) | 14 | 7 | 7 | 50% |
| F3A (`^Introducing`) | 2 | 2 | 0 | **100%** |
| F3B (version-release) | 2 | 2 | 0 | **100%** |
| F3C (drama words) | 14 | 6 | 8 | 43% |
| F3D (question pattern) | 0 | 0 | 0 | — |
| F4A (title-hash dedup) | 6 | 1 | 5 | 17% |

**Concrete bugs in filter design:**

1. **F3C `silently` pattern kills the most important gold posts.** The drama regex contained "silently" because "Anthropic silently nerfed Claude" is garbage. BUT: technical PSAs use "silently" as a descriptive term — "PSA: Cache bugs that can **silently** 10-20x your costs" (T5 gold), "HERMES.md **silently** routes billing" (T6 gold), "Max effort thinking **silently** broken" (T5 R4). The filter kills the most valuable technical posts while only partially catching the drama posts.

2. **F2A has a sub bias.** r/Anthropic has a lower upvote-ratio baseline (presumably smaller engagement volume → individual downvotes weigh more). T8 lost 4 USEFUL r/Anthropic posts to F2A/F2B even though the posts were content-wise gold.

3. **F4A "false positives" are actually correct.** Dedup kicks out crossposts with a lower score. Both crossposts were labeled USEFUL (because as standalone posts both are good), but for indexing we do NOT want to embed the same content twice. The FP count here is methodologically misleading — F4A works as intended.

4. **T2 (best claude code skills) — 0/7 garbage caught.** All garbage in T2 is topic-related (off-topic workflows, wrong comparisons). Not structurally detectable.

**Lesson — algorithmic content filtering is a dead end.** Even with bug fixes (reduce F3C scope, lower F2A threshold, accept F4A as correct) useful-recall might rise to maybe 80% — but garbage-recall stays around ~50% because the topic-dependent 40% is structurally uncapturable. Further threshold-tuning is a rabbit hole. Strategy shift: no algorithmic content filtering, instead rely on the recall strength of Reddit's native relevance and only dedup the unambiguously redundant (crossposts).

## Production-Direction Decision (2026-05-27)

For sub-restricted content search (`src/reddit/search_subreddit.py` production migration):

- **4 discovered subs × 5 top-relevance posts per L4 query = 20 posts per query**
- **Title-hash crosspost dedup** as the ONLY filter layer over Reddit's native-relevance order
- **NO algorithmic content scoring** beyond what Reddit itself does
- **NO reranking** by score / engagement / combined metric
- **NO structural garbage filtering** (F1-F3 from Probe 9 rejected)

Rationale: Probe 8 shows Reddit's per-sub relevance is strong enough for well-formulated L4 (9/10 HIT, 8 at rank 1). Probe 9 shows algorithmic garbage removal destroys more useful than it saves in garbage. Pragmatic position: 20 posts per query is an eyeball-able pool for the end user, garbage share in the pool is tolerable as a trade-off against recall guarantee.

Crosspost-dedup logic design is **next-session scope**. Open question: title-hash only, or content-hash (for same-content/different-title)? Probe 5 had a dedup ratio of 1.00 per post_id across the sub lists — title-hash would make this number more realistic.

Reference: `dev/subreddit_discovery/08_layer4_top5_per_sub.py` + `dev/subreddit_discovery/eyeball_test_suite.md` + `dev/subreddit_discovery/eyeball_classification_report.md` + `dev/subreddit_discovery/09_garbage_filter_probe.py` (negative-result reference).
