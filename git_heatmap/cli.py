"""Command-line interface for git-heatmap."""

import argparse
import sys
from datetime import timedelta, date

from .parser import get_git_log, get_current_author, aggregate_by_date, aggregate_by_hour_day
from .renderer import render_calendar_heatmap, render_hourly_heatmap, render_summary


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        prog="git-heatmap",
        description="Visualize git commit activity as a terminal heatmap.",
    )
    p.add_argument(
        "--mode",
        choices=["calendar", "hourly"],
        default="calendar",
        help="Heatmap mode: calendar (default) or hourly",
    )
    p.add_argument(
        "--weeks",
        type=int,
        default=26,
        help="Number of weeks to show in calendar mode (default: 26)",
    )
    p.add_argument(
        "--author",
        type=str,
        default=None,
        help="Filter by author name (default: current git user)",
    )
    p.add_argument(
        "--all-authors",
        action="store_true",
        help="Include commits from all authors",
    )
    p.add_argument(
        "--since",
        type=str,
        default=None,
        help="Only commits after this date (e.g. 2024-01-01)",
    )
    p.add_argument(
        "--until",
        type=str,
        default=None,
        help="Only commits before this date",
    )
    p.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI colors",
    )
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    # Determine author filter
    author = None
    if not args.all_authors:
        author = args.author or get_current_author()

    # Compute date range for calendar mode
    since = args.since
    if not since and args.mode == "calendar":
        since = (date.today() - timedelta(weeks=args.weeks)).isoformat()

    # Fetch commits
    try:
        commits = get_git_log(author=author, since=since, until=args.until)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if not commits:
        who = f"author '{author}'" if author else "any author"
        print(f"No commits found for {who}.")
        sys.exit(0)

    total = len(commits)

    # Render
    if args.mode == "calendar":
        date_counts = aggregate_by_date(commits)
        print()
        print(f"  Git Heatmap — Calendar View ({total} commits)")
        print()
        print(render_calendar_heatmap(date_counts, weeks=args.weeks, no_color=args.no_color))
        print()
        print("  Summary")
        print("  ───────")
        print(render_summary(date_counts, total))
        print()
    elif args.mode == "hourly":
        hour_day_counts = aggregate_by_hour_day(commits)
        print()
        print(f"  Git Heatmap — Hourly View ({total} commits)")
        print()
        print(render_hourly_heatmap(hour_day_counts, no_color=args.no_color))
        print()


if __name__ == "__main__":
    main()
