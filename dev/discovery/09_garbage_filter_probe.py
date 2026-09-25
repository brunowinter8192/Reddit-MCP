#!/usr/bin/env python3
# INFRASTRUCTURE
from garbage_filter_parse import parse_all_mds
from garbage_filter_filters import apply_filter_pipeline
from garbage_filter_report import REPORT_DIR, REPORT_PATH, build_report, compute_summary


# ORCHESTRATOR

def main() -> None:
    prepare_report_dir()
    posts = parse_all_mds()
    posts = apply_filter_pipeline(posts)
    summary = compute_summary(posts)
    write_report_file(posts, summary)
    print_done(summary)


# FUNCTIONS

def prepare_report_dir() -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)


def write_report_file(posts: list[dict], summary: dict) -> None:
    REPORT_PATH.write_text(build_report(posts, summary))


def print_done(summary: dict) -> None:
    print(
        f"[DONE] posts={summary['total']} | dropped={summary['dropped']} | survived={summary['survived']} | "
        f"garbage_recall={summary['garbage_recall']:.0%} ({summary['garbage_caught']}/{summary['label_totals']['G']}) | "
        f"useful_recall={summary['useful_recall']:.0%} ({summary['surv_labels']['U']}/{summary['label_totals']['U']}) | "
        f"report={REPORT_PATH}"
    )


if __name__ == "__main__":
    main()
