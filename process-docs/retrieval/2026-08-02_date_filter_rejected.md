# Date Filter Rejected in Favour of Sort Mode (2026-08-02)

Design discussion that happened only in the orchestrator↔user chat. No code produced by this entry — it records the option that was NOT built and why, so the reasoning is not re-derived later. The option that WAS built is covered by this area's other 2026-08-02 entries.

## Driving Case

Consumer-electronics research ("hair dryer recommendations"). No timeless truth exists — product lineups, prices and firmware change continuously. What the user wants is the intersection of *on-topic* and *current*. `sort=relevance` (the hardcoded production value at the time) optimises only the first half: it ranks a perfect keyword match from years ago above a hands-on report from weeks ago.

## Option A — Date Floor Flag (rejected)

Proposal: one flag on `index_subreddits`, "no results older than YEAR", applied to the existing relevance pipeline.

Three findings killed it:

**1. Reddit has no absolute date filter.** The search endpoint's `t` parameter accepts only `hour|day|week|month|year|all` (per `www_reddit_com_dev_api.md` in the `reddit-cli-reference` collection) — a sliding relative window, not a calendar bound. An absolute floor could only be approximated by a coarse API pre-filter plus an exact post-filter on `created_utc` in our own code. Two-stage, two places to get wrong.

**2. A rear filter forces a bigger front pool.** Production fetches 5 posts per sub, single mode (4 subs × 5 = 20 posts in a live run this date). Cutting that by date leaves single digits — too thin for a purchase decision. Compensating means pulling the levers the pool-size question is about (limit ↑, multi-mode fan-out), which multiplies indexing cost. The filter would have dragged an unrelated, expensive change behind it.

**3. Index-time filter ≠ search-time filter.** The corpus is persistent (661 docs at the time of this discussion). A flag on `index_subreddits` governs what ENTERS the corpus; it cannot suppress old documents from earlier runs at query time. The user's phrasing ("no results older than X") described the search side, the proposed flag sat on the ingest side.

## Option B — Sort Mode (chosen, user's proposal)

Switch the sort criterion instead of filtering after the fact. `hot` weights recency-plus-engagement natively inside Reddit's own ranking, so currency comes out of the ordering itself: same pool size, same call count, same indexing cost, one changed parameter.

Evidence from the Reddit UI (user-supplied screenshots, r/ClaudeCode × "caching"): under Relevanz the top hits were 3–5 months old; under Heiß they were 2–9 days old and three of them carried the query topic in the title. In the low-traffic r/BeautyDE × "föhn" the same comparison showed Heiß and Neu nearly identical for the first five results — the caveat that `hot` degenerates toward chronology where there is too little engagement to weight on.

## Side Finding — Search-Side Filtering Already Exists

Once post dates entered the filename (same date, separate entry in this area), `rag-cli search --document '%__2026-%'` filters the corpus by year with no code change: the filter is a SQL LIKE on the document name, and `rag-cli`'s result formatter prints the document name on every hit. Verified 2026-08-02 via `rag-cli list_documents reddit-cli-posts --document '%__2026-%'` → returned exactly the 19 date-stamped documents, legacy 2-segment files excluded.

This closes the search-side half of the original request without a flag. The ingest side is covered by the sort mode.

## Scope Note

Choosing `hot` pulls exactly ONE of the fetch levers under investigation (sort mode). Limit increase, multi-mode fan-out, listing endpoints and pagination remain untouched and unmeasured — the indexing-cost-vs-coverage question they belong to is unaffected by this session.
