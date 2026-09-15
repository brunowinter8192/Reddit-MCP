#!/usr/bin/env python3
# INFRASTRUCTURE
from garbage_filter_parse import parse_all_mds
from garbage_filter_filters import apply_filter_pipeline
from garbage_filter_report import REPORT_DIR, REPORT_PATH, build_report


# ORCHESTRATOR

# Parse 200 posts from 10 MDs, apply filter pipeline, write report, print [DONE]
def main() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    posts = parse_all_mds()
    posts = apply_filter_pipeline(posts)
    REPORT_PATH.write_text(build_report(posts))

    dropped         = sum(1 for p in posts if p['filter'])
    garbage_dropped = sum(1 for p in posts if p['filter'] and p['gt_label'] == 'G')
    useful_survived = sum(1 for p in posts if not p['filter'] and p['gt_label'] == 'U')
    print(
        f"[DONE] posts=200 | dropped={dropped} | survived={200 - dropped} | "
        f"garbage_recall={garbage_dropped / 100:.0%} | "
        f"useful_recall={useful_survived / 57:.0%} | report={REPORT_PATH}"
    )


if __name__ == "__main__":
    main()
