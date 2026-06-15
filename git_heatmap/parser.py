"""Parse git log output into structured commit data."""

import subprocess
import re
from datetime import datetime, timedelta
from typing import List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class Commit:
    timestamp: datetime
    author: str


def get_git_log(
    author: Optional[str] = None,
    since: Optional[str] = None,
    until: Optional[str] = None,
) -> List[Commit]:
    """Run git log and parse commits."""
    cmd = ["git", "log", "--format=%H|%aI|%an"]
    if author:
        cmd.extend(["--author", author])
    if since:
        cmd.extend(["--since", since])
    if until:
        cmd.extend(["--until", until])

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True,
            cwd=".",
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"git log failed: {e.stderr.strip()}")
    except FileNotFoundError:
        raise RuntimeError("git is not installed or not in PATH")

    commits = []
    for line in result.stdout.strip().splitlines():
        if not line:
            continue
        parts = line.split("|", 2)
        if len(parts) < 3:
            continue
        _, date_str, author_name = parts
        try:
            # Parse ISO 8601 author date
            # Format: 2024-01-15T10:30:00+05:00
            ts = datetime.fromisoformat(date_str)
            commits.append(Commit(timestamp=ts, author=author_name))
        except ValueError:
            continue

    return commits


def get_current_author() -> Optional[str]:
    """Get the current git user's name."""
    try:
        result = subprocess.run(
            ["git", "config", "user.name"],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def aggregate_by_date(commits: List[Commit]) -> dict:
    """Aggregate commits by date. Returns {date: count}."""
    counts = {}
    for c in commits:
        d = c.timestamp.date()
        counts[d] = counts.get(d, 0) + 1
    return counts


def aggregate_by_hour_day(commits: List[Commit]) -> dict:
    """Aggregate commits by (day_of_week, hour). Returns {(dow, hour): count}."""
    counts = {}
    for c in commits:
        dow = c.timestamp.weekday()  # 0=Monday
        hour = c.timestamp.hour
        key = (dow, hour)
        counts[key] = counts.get(key, 0) + 1
    return counts
