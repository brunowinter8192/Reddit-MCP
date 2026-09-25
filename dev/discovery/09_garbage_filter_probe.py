#!/usr/bin/env python3
# INFRASTRUCTURE
from garbage_filter_parse import parse_all_mds
from garbage_filter_filters import apply_filter_pipeline
from garbage_filter_report import REPORT_DIR, REPORT_PATH, build_report


# ORCHESTRATOR

def main() -> None:
    prepare_report_dir()
    posts = parse_all_mds()
    posts = apply_filter_pipeline(posts)
    write_report_file(posts)
    print_done(posts)


# FUNCTIONS

def prepare_report_dir() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def write_report_file(posts: list[dict]) -> None:
    REPORT_PATH.write_text(build_report(posts))


def print_done(posts: list[dict]) -> None:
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
