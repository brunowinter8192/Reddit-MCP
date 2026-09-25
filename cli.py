#!/usr/bin/env python3
# INFRASTRUCTURE
import logging
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import argparse
from pathlib import Path

from src.reddit.index_subreddits import index_subreddits_workflow
from src.reddit.search_subreddits import search_subreddits_workflow

LOG_DIR = Path(__file__).parent / "src" / "logs"

HELP_TEXT = (
    "This CLI has no help text. Invoke the skill reddit-cli-search via "
    "the Skill tool and follow it exactly. Do not guess flags."
)


# ORCHESTRATOR

def main():
    configure_logging()
    args = build_parser().parse_args()
    print(dispatch(args))


# FUNCTIONS

def configure_logging():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.FileHandler(LOG_DIR / "reddit-cli.log")],
    )


def build_parser():
    parser = NoHelpParser(
        prog="cli.py",
        description="Reddit CLI — search_subreddits + index_subreddits (drilldown pipe)."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    build_parsers(sub)
    return parser


class NoHelpParser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, HELP_TEXT + "\n")

    def print_help(self, file=None):
        print(HELP_TEXT, file=file or sys.stderr)
        self.exit(2)


def build_parsers(sub):
    p = sub.add_parser("search_subreddits", help="Find subreddit communities by topic.")
    p.add_argument("query", help="Topic to find subreddits for")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "activity"],
                   default="relevance")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("index_subreddits",
                       help="Fan-out search across N subreddits and index results into RAG.")
    p.add_argument("query", help="Search terms")
    p.add_argument("subreddits", nargs='+', help="One or more subreddit names without r/ prefix")
    p.add_argument("--skip-index", dest="skip_index", action="store_true", default=False,
                   help="Write MDs but skip RAG indexing (inspect output before committing to index)")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "hot"],
                   default="relevance",
                   help="Search sort mode: relevance (stable topics) or hot (fast-moving topics)")

    p = sub.add_parser("deep",
                       help="Single-subreddit deep-dive: 50 most relevant posts for a query.")
    p.add_argument("query", help="Search terms")
    p.add_argument("subreddit", help="One subreddit name without r/ prefix")
    p.add_argument("--skip-index", dest="skip_index", action="store_true", default=False,
                   help="Write MDs but skip RAG indexing (inspect output before committing to index)")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "hot"],
                   default="relevance",
                   help="Search sort mode: relevance (stable topics) or hot (fast-moving topics)")


def dispatch(args):
    if args.cmd == "search_subreddits":
        return search_subreddits_workflow(args.query, args.sort_by, args.limit)
    if args.cmd == "index_subreddits":
        return index_subreddits_workflow(args.query, args.subreddits, skip_index=args.skip_index, sort_by=args.sort_by)
    if args.cmd == "deep":
        return index_subreddits_workflow(args.query, [args.subreddit], skip_index=args.skip_index, limit=50, sort_by=args.sort_by)
    raise ValueError(f"unknown command: {args.cmd}")


if __name__ == "__main__":
    main()
