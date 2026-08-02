
# Search Sort Mode as a CLI Flag — relevance | hot (2026-08-02)

## Context

`fetch_sub_posts()` (`src/reddit/fetch_posts.py`) hardcoded `sort=relevance` on `/r/{sub}/search`. A separate probe (2026-05-26, referenced but not re-run this session) measured Reddit's 5 sort modes as NEARLY DISJOINT — 8 of 10 mode-pairs zero overlap — meaning `hot` returns substantially different posts, not a reshuffle. Motivation: fast-moving topics (consumer electronics, model versions, pricing, tooling) have no timeless-truth answer; `relevance` ranks an old perfect-keyword-match over a recent hands-on report, `hot` weights recency-plus-engagement natively.

Only 2 of the 5 modes exposed: `relevance` (unchanged default) and `hot`. `t` stays `"all"` — `hot` weights recency internally, an extra time cut is redundant/unwanted. Default MUST stay `relevance`: a separate 2026-05-28 probe (probe 8) measured 9/10 target posts found (8 at rank 1) under `relevance` — that precision must not silently shift for existing callers.

## Implementation

Plumbing: `cli.py --sort-by {relevance,hot}` (both `index_subreddits` and `deep` subparsers, default `relevance`) → `index_subreddits_workflow(sort_by=...)` → `fetch_all_subs(..., sort_by)` → `fetch_sub_posts(..., sort_by)` → `params["sort"]`.

**Closure capture.** `fetch_all_subs` wraps `fetch_sub_posts` in a `_fetch` closure passed to `keyword_fallback()` (which re-invokes it with progressively shorter queries on 0-result retries). `sort_by` is a loop-invariant (not per-sub like `_sub`), but captured the same way regardless — `_sort_by=sort_by` default-arg — to keep the pattern uniform with `_sub=sub` and avoid relying on reader knowledge of which captured variables are loop-variant vs not.

**Summary reporting.** `build_summary()` gained `sort_by`, surfaced as `- Sort: {sort_by}` in Run details on every return path, including the `RuntimeError`/"INDEXING BLOCKED" early return in the orchestrator (that path bypasses `build_summary()` entirely) — otherwise a blocked run's staged-but-unindexed posts would leave no record of which mode produced them.

**Flag naming collision-check.** `search_subreddits` already owns `--sort-by {relevance,activity}` on ITS OWN subparser. `index_subreddits`/`deep` reusing `--sort-by {relevance,hot}` on their own subparsers is not a collision — argparse subparsers are independent namespaces — but the shared flag NAME with a DIFFERENT choice set is a source of confusion if not documented per-subcommand, which is why the SKILL.md table lists the choices explicitly per command rather than once globally.

## Verification (2026-08-02, live API, `--skip-index`)

Query `"claude api pricing"`, sub `ClaudeAI`, run once per mode:
- `relevance`: 5 new posts, ids `{1v5h6o9, 1uymb54, 1ukgpbv, 1sh2scb, 1sc6lea}`, post dates spread 2026-04-04 → 2026-07-24.
- `hot` (run immediately after, same corpus state): 5 new posts, ids `{1vcnz8w, 1vc0gl8, 1vbvdzl, 1va6ldn, 1v92maj}`, post dates tightly clustered 2026-07-24 → 2026-08-01.
- Sets fully disjoint — the `hot` run reported 0 post_id duplicates against the corpus the `relevance` run had just written, which is only possible if the API genuinely returned a different post set, proving the parameter reaches Reddit (not silently ignored/defaulted).

Real-world case, query `"föhn"`, sub `BeautyDE` (a low-traffic sub — chosen deliberately to probe the caveat):
- `relevance`: 5 posts, every title contains the literal keyword "Föhn" (`Föhn für Locken?`, `Dyson Föhn?`, etc.), dates 2025-11-15 → 2026-03-02.
- `hot`: 3 new + 2 duplicates against the relevance set. The 3 new: `Laifen Haartrockner Erfahrungen` (2026-07-07, ~26 days before the run's clock date 2026-08-02 — matched only via the "Haartrockner" synonym, no literal "Föhn" in the title, something `relevance` never surfaced), plus two THEMATICALLY UNRELATED recent posts (`Haarwax von früher gesucht`, `Einfache Haarpflege für bisherigen 2-in-1-Shampoo-Nutzer?`). This is the low-traffic-sub caveat observed live, not hypothesized: `hot` finds the genuinely relevant recent post but at the cost of chronology noise — exactly what went into the SKILL.md decision rule.

## Decision Encoded in SKILL.md

`relevance` default for stable-fact topics (precision-first); `hot` for fast-moving topics where recency is the quality criterion; explicit caveat that `hot` degenerates toward chronology in low-traffic subs, costing precision — strong and clean only in high-traffic subs. Written into `skills/reddit-cli-search/SKILL.md` "Choosing `--sort-by`" section — the load-bearing deliverable per the driving requirement (an unused flag is dead weight).

## Deferred / Out of Scope

No fan-out over multiple sort modes in one run, no limit increase, no changes to comment selection/cleaning/date-rendering (those are separate concerns — see this area's other 2026-08-02 entry on inline dates). The 2026-05-26 disjointness probe and 2026-05-28 probe-8 relevance-precision measurement were not re-run this session — cited from prior work as the basis for scope (2 modes only) and the default-preservation constraint, not re-verified.
