# Garbage filter probe 09: ground truth reconciliation (2026-09-25)

## Problem
`dev/discovery/09_garbage_filter_probe.py` printed `garbage_recall=43%` while `dev/discovery/md/09_2026-05-27_initial.md` said `Garbage Recall 48% (48/100)`.

## Finding
- Parsed labels (`GROUND_TRUTH` in `garbage_filter_parse.py`): 200 posts, GARBAGE=95, USEFUL=56, PARTIAL=49.
- All 40 per-sub label rows (10 tupels x 4 subs) in the hand classification tables (area `discovery`, eyeball classification report) are identical to `GROUND_TRUTH`. No parse issue, no label-source mismatch.
- The hand `Counts:` lines and Summary totals (USEFUL=57 / PARTIAL=43 / GARBAGE=100) do not equal the sum of the hand's own tables. Arithmetic errors in five tupels (U/P/G, hand vs table sum): T1 11/5/4 vs 10/6/4; T2 6/6/8 vs 6/7/7; T4 5/4/11 vs 5/5/10; T5 8/4/8 vs 8/5/7; T6 2/7/11 vs 2/9/9. T3, T7, T8, T9, T10 are consistent.
- Old script: 43 dropped G / hard 100 = 43%. Old report: 100 - 52 surviving G = 48, also hard 100. The correct caught count is 95 - 52 = 43 (the old report's own per-tupel "Garbage Removed" column already summed to 43/95).

## Decision
Ground truth = per-post labels (95/56/49). The tables are the primary data, the totals were derived from them incorrectly. The older process-docs still quote 100/57/48%/68%; they are not edited, this entry is the correction.

## Change (regenerated 2026-09-25)
- `garbage_filter_report.py` gained `compute_summary(posts)`; report and stdout both consume its result. No hard-coded 200/100/57 remain.
- Report file name and the fixed `Generated: 2026-05-27` date are kept (the date names the input data).

## Old vs new report (only these lines changed)
| Line | Old | New | Reason |
|---|---|---|---|
| Ground-truth | 57/43/100 | 56/49/95 | actual label counts |
| Garbage Recall | 48% (48/100) | 45% (43/95) | 95 - 52 surviving = 43 caught, denominator 95 |
| Useful Recall | 68% (39/57) | 70% (39/56) | denominator 56 |
| FN table total row | 52 / 100 | 52 / 95 | garbage total |
Unchanged: dropped 78, survived 122, per-filter TP/FP, precision, tier rollup, 35 false positives.

## Verification
Probe stdout: `posts=200 | dropped=78 | survived=122 | garbage_recall=45% (43/95) | useful_recall=70% (39/56)`, matching the report headline.

## Process notes for a successor
- Fastest way to locate the discrepancy: parse the per-sub label rows out of the hand classification tables and compare them programmatically to `GROUND_TRUTH`, then compare the hand `Counts:` lines to the table sums. Doing it by eye across 40 rows would have been slow.
- Do not chase the parser first: it only indexes `GROUND_TRUTH[tupel][sub][rank-1]`, and the dict was already correct.
- The regenerated report differs from the old one in exactly 5 lines (7 diff lines); anything more means an unintended change.
- Recall metrics are now derived from `compute_summary`; if labels in `GROUND_TRUTH` change, only that dict needs editing.
- Open point (not done): the hand classification itself was not re-audited, only its totals.
