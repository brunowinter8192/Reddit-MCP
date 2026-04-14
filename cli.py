#!/usr/bin/env python3
import os
import sys

# Ensure src.reddit.* imports resolve regardless of working directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import argparse
import asyncio

from src.reddit.search_posts import search_posts_workflow
from src.reddit.search_subreddit import search_subreddit_workflow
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


def main():
    parser = argparse.ArgumentParser(
        prog="cli.py",
        description="Reddit CLI — 14 tools for searching, browsing, and interacting with Reddit."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    # ── search_posts ──────────────────────────────────────────────────────────
    p = sub.add_parser("search_posts", help="Search Reddit posts globally.")
    p.add_argument("query", help="Search terms (e.g., 'python async programming')")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "hot", "top", "new", "comments"],
                   default="relevance")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    # ── search_subreddit ──────────────────────────────────────────────────────
    p = sub.add_parser("search_subreddit", help="Search posts within a subreddit.")
    p.add_argument("subreddit", help="Subreddit name without r/ prefix")
    p.add_argument("query", help="Search terms within the subreddit")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "hot", "top", "new", "comments"],
                   default="relevance")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    # ── get_post_comments ─────────────────────────────────────────────────────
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

    # ── get_hot_posts ─────────────────────────────────────────────────────────
    p = sub.add_parser("get_hot_posts", help="Trending posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)

    # ── get_top_posts ─────────────────────────────────────────────────────────
    p = sub.add_parser("get_top_posts", help="Top-scored posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="week")
    p.add_argument("--limit", type=int, default=25)

    # ── get_rising_posts ──────────────────────────────────────────────────────
    p = sub.add_parser("get_rising_posts", help="Rising posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)

    # ── get_new_posts ─────────────────────────────────────────────────────────
    p = sub.add_parser("get_new_posts", help="Newest posts in a subreddit.")
    p.add_argument("subreddit")
    p.add_argument("--limit", type=int, default=25)

    # ── search_subreddits ─────────────────────────────────────────────────────
    p = sub.add_parser("search_subreddits", help="Find subreddit communities by topic.")
    p.add_argument("query", help="Topic to find subreddits for")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["relevance", "activity"],
                   default="relevance")
    p.add_argument("--limit", type=int, default=25)

    # ── get_user_posts ────────────────────────────────────────────────────────
    p = sub.add_parser("get_user_posts", help="Posts submitted by a Reddit user.")
    p.add_argument("username", help="Reddit username without u/ prefix")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["hot", "new", "top", "controversial"],
                   default="new")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    # ── get_user_comments ─────────────────────────────────────────────────────
    p = sub.add_parser("get_user_comments", help="Comments by a Reddit user.")
    p.add_argument("username", help="Reddit username without u/ prefix")
    p.add_argument("--sort-by", dest="sort_by",
                   choices=["hot", "new", "top", "controversial"],
                   default="new")
    p.add_argument("--time-filter", dest="time_filter",
                   choices=["hour", "day", "week", "month", "year", "all"],
                   default="all")
    p.add_argument("--limit", type=int, default=25)

    # ── reply_to_post ─────────────────────────────────────────────────────────
    p = sub.add_parser("reply_to_post", help="Post a top-level comment on a Reddit post.")
    p.add_argument("subreddit")
    p.add_argument("post_id")
    p.add_argument("text", help="Comment text to post")
    p.add_argument("--confirm", action="store_true", default=False,
                   help="Actually post (omit for dry-run preview)")

    # ── reply_to_comment ──────────────────────────────────────────────────────
    p = sub.add_parser("reply_to_comment", help="Reply to an existing Reddit comment.")
    p.add_argument("subreddit")
    p.add_argument("comment_id")
    p.add_argument("text", help="Reply text")
    p.add_argument("--confirm", action="store_true", default=False,
                   help="Actually post (omit for dry-run preview)")

    # ── delete_comment ────────────────────────────────────────────────────────
    p = sub.add_parser("delete_comment", help="Delete own comment.")
    p.add_argument("comment_id")

    # ── get_inbox ─────────────────────────────────────────────────────────────
    p = sub.add_parser("get_inbox", help="Check Reddit inbox.")
    p.add_argument("--where", choices=["inbox", "unread", "sent"], default="inbox")
    p.add_argument("--limit", type=int, default=25)

    # ── Dispatch ──────────────────────────────────────────────────────────────
    args = parser.parse_args()

    if args.cmd == "search_posts":
        result = search_posts_workflow(args.query, args.sort_by, args.time_filter, args.limit)

    elif args.cmd == "search_subreddit":
        result = search_subreddit_workflow(
            args.subreddit, args.query, args.sort_by, args.time_filter, args.limit
        )

    elif args.cmd == "get_post_comments":
        result = get_post_comments_workflow(
            args.subreddit, args.post_id, args.sort_by, args.limit,
            args.filter_spam, args.min_length, args.comment_id, args.context
        )

    elif args.cmd == "get_hot_posts":
        result = get_hot_posts_workflow(args.subreddit, args.limit)

    elif args.cmd == "get_top_posts":
        result = get_top_posts_workflow(args.subreddit, args.time_filter, args.limit)

    elif args.cmd == "get_rising_posts":
        result = get_rising_posts_workflow(args.subreddit, args.limit)

    elif args.cmd == "get_new_posts":
        result = get_new_posts_workflow(args.subreddit, args.limit)

    elif args.cmd == "search_subreddits":
        result = search_subreddits_workflow(args.query, args.sort_by, args.limit)

    elif args.cmd == "get_user_posts":
        result = get_user_posts_workflow(
            args.username, args.sort_by, args.time_filter, args.limit
        )

    elif args.cmd == "get_user_comments":
        result = get_user_comments_workflow(
            args.username, args.sort_by, args.time_filter, args.limit
        )

    elif args.cmd == "reply_to_post":
        result = asyncio.run(
            reply_to_post_workflow(args.subreddit, args.post_id, args.text, args.confirm)
        )

    elif args.cmd == "reply_to_comment":
        result = asyncio.run(
            reply_to_comment_workflow(args.subreddit, args.comment_id, args.text, args.confirm)
        )

    elif args.cmd == "delete_comment":
        result = asyncio.run(delete_comment_workflow(args.comment_id))

    elif args.cmd == "get_inbox":
        result = asyncio.run(get_inbox_workflow(args.where, args.limit))

    else:
        parser.error(f"Unknown command: {args.cmd}")

    print(result[0].text)


if __name__ == "__main__":
    main()
