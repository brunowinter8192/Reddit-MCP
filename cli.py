#!/usr/bin/env python3
# INFRASTRUCTURE
import logging
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import argparse
import asyncio
from pathlib import Path

from src.reddit.search_posts import search_posts_workflow
from src.reddit.index_subreddits import index_subreddits_workflow
from src.reddit.get_post_comments import get_post_comments_workflow
from src.reddit.get_hot_posts import get_hot_posts_workflow
from src.reddit.get_top_posts import get_top_posts_workflow
from src.reddit.get_new_posts import get_new_posts_workflow
from src.reddit.get_rising_posts import get_rising_posts_workflow
from src.reddit.get_user_posts import get_user_posts_workflow
from src.reddit.get_user_comments import get_user_comments_workflow
from src.reddit.search_subreddits import search_subreddits_workflow
from src.reddit.reply_to_post import reply_to_post_workflow
from src.reddit.reply_to_comment import reply_to_comment_workflow
from src.reddit.delete_comment import delete_comment_workflow
from src.reddit.get_inbox import get_inbox_workflow


# ORCHESTRATOR

# Build argument parser, dispatch subcommand, print result
def main():
    log_dir = Path(__file__).parent / "src" / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.FileHandler(log_dir / "reddit_mcp.log")],
    )
    parser = argparse.ArgumentParser(
        prog="cli.py",
        description="Reddit CLI — 14 tools for searching, browsing, and interacting with Reddit."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    build_search_parsers(sub)
    build_feed_parsers(sub)
    build_user_parsers(sub)
    build_write_parsers(sub)
    args = parser.parse_args()
    result = dispatch_search(args) or dispatch_feed(args) or dispatch_user(args) or dispatch_write(args)
    print(result[0].text)


# FUNCTIONS

# Register search and content-retrieval subcommands
def build_search_parsers(sub):
    p = sub.add_parser("search_posts", help="Search Reddit posts globally.")
    p.add_argument("query", help="Search terms (e.g., 'python async programming')")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "hot", "top", "new", "comments"],
                   default="relevance")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("index_subreddits",
                       help="Fan-out search across N subreddits and index results into RAG (background-mode recommended; ~75-100s).")
    p.add_argument("query", help="Search terms")
    p.add_argument("subreddits", nargs='+', help="One or more subreddit names without r/ prefix")
    p.add_argument("--skip-index", dest="skip_index", action="store_true", default=False,
                   help="Write MDs but skip RAG indexing (inspect output before committing to index)")

    p = sub.add_parser("get_post_comments", help="Read post and full comment tree.")
    p.add_argument("subreddit", help="Subreddit name without r/ prefix")
    p.add_argument("post_id", help="Post ID (alphanumeric, e.g., '1abc2de')")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["best", "top", "new", "controversial", "old", "qa"],
                   default="best")
    p.add_argument("--limit", type=int, default=50)
    p.add_argument("--filter-spam", dest="filter_spam", action="store_true", default=False)
    p.add_argument("--min-length", dest="min_length", type=int, default=0)
    p.add_argument("--comment-id", dest="comment_id", default="",
                   help="Focus on a specific comment subtree")
    p.add_argument("--context", type=int, default=0,
                   help="Parent context levels when using --comment-id")

    p = sub.add_parser("search_subreddits", help="Find subreddit communities by topic.")
    p.add_argument("query", help="Topic to find subreddits for")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "activity"],
                   default="relevance")
    p.add_argument("--limit", type=int, default=25)


# Register subreddit feed listing subcommands
def build_feed_parsers(sub):
    p = sub.add_parser("get_hot_posts", help="Trending posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("get_top_posts", help="Top-scored posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="week")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("get_rising_posts", help="Rising posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("get_new_posts", help="Newest posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)


# Register user-scoped subcommands
def build_user_parsers(sub):
    p = sub.add_parser("get_user_posts", help="Posts submitted by a Reddit user.")
    p.add_argument("username", help="Reddit username without u/ prefix")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["hot", "new", "top", "controversial"],
                   default="new")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    p = sub.add_parser("get_user_comments", help="Comments by a Reddit user.")
    p.add_argument("username", help="Reddit username without u/ prefix")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["hot", "new", "top", "controversial"],
                   default="new")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)


# Register write and authenticated subcommands
def build_write_parsers(sub):
    p = sub.add_parser("reply_to_post", help="Post a top-level comment on a Reddit post.")
    p.add_argument("subreddit")
    p.add_argument("post_id")
    p.add_argument("text", help="Comment text to post")
    p.add_argument("--confirm", action="store_true", default=False,
                   help="Actually post (omit for dry-run preview)")

    p = sub.add_parser("reply_to_comment", help="Reply to an existing Reddit comment.")
    p.add_argument("subreddit")
    p.add_argument("comment_id")
    p.add_argument("text", help="Reply text")
    p.add_argument("--confirm", action="store_true", default=False,
                   help="Actually post (omit for dry-run preview)")

    p = sub.add_parser("delete_comment", help="Delete own comment.")
    p.add_argument("comment_id")

    p = sub.add_parser("get_inbox", help="Check Reddit inbox.")
    p.add_argument("--where", choices=["inbox", "unread", "sent"], default="inbox")
    p.add_argument("--limit", type=int, default=25)


# Dispatch search and content-retrieval subcommands
def dispatch_search(args):
    if args.cmd == "search_posts":
        return search_posts_workflow(args.query, args.sort_by, args.time_filter, args.limit)
    if args.cmd == "index_subreddits":
        return index_subreddits_workflow(args.query, args.subreddits, skip_index=args.skip_index)
    if args.cmd == "get_post_comments":
        return get_post_comments_workflow(
            args.subreddit, args.post_id, args.sort_by, args.limit,
            args.filter_spam, args.min_length, args.comment_id, args.context
        )
    if args.cmd == "search_subreddits":
        return search_subreddits_workflow(args.query, args.sort_by, args.limit)
    return None


# Dispatch subreddit feed subcommands
def dispatch_feed(args):
    if args.cmd == "get_hot_posts":
        return get_hot_posts_workflow(args.subreddit, args.limit)
    if args.cmd == "get_top_posts":
        return get_top_posts_workflow(args.subreddit, args.time_filter, args.limit)
    if args.cmd == "get_rising_posts":
        return get_rising_posts_workflow(args.subreddit, args.limit)
    if args.cmd == "get_new_posts":
        return get_new_posts_workflow(args.subreddit, args.limit)
    return None


# Dispatch user-scoped subcommands
def dispatch_user(args):
    if args.cmd == "get_user_posts":
        return get_user_posts_workflow(
            args.username, args.sort_by, args.time_filter, args.limit
        )
    if args.cmd == "get_user_comments":
        return get_user_comments_workflow(
            args.username, args.sort_by, args.time_filter, args.limit
        )
    return None


# Dispatch write and authenticated subcommands
def dispatch_write(args):
    if args.cmd == "reply_to_post":
        return asyncio.run(
            reply_to_post_workflow(args.subreddit, args.post_id, args.text, args.confirm)
        )
    if args.cmd == "reply_to_comment":
        return asyncio.run(
            reply_to_comment_workflow(args.subreddit, args.comment_id, args.text, args.confirm)
        )
    if args.cmd == "delete_comment":
        return asyncio.run(delete_comment_workflow(args.comment_id))
    if args.cmd == "get_inbox":
        return asyncio.run(get_inbox_workflow(args.where, args.limit))
    return None


if __name__ == "__main__":
    main()
