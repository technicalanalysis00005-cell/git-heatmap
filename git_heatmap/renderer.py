"""Render heatmaps in the terminal."""

from datetime import date, timedelta
from typing import Dict, Tuple, Optional


# ANSI color codes for heatmap (256-color: shades of green like GitHub)
# 0 commits: dim, low: dark green, mid: medium green, high: bright green
COLORS_NO_COLOR = {
    0: " ",
    1: "░",
    2: "▒",
    3: "▓",
    4: "█",
}

# 256-color ANSI: 232-255 are grayscale, 22-28 are greens
# We'll use a green gradient: 22 (dark) -> 28 (bright) -> 46 (vivid)
BLOCKS = [" ", "░", "▒", "▓", "█"]
ANSI_COLORS = [
    "\033[38;5;236m",  # 0 commits - very dim
    "\033[38;5;22m",   # low - dark green
    "\033[38;5;28m",   # medium-low
    "\033[38;5;34m",   # medium
    "\033[38;5;40m",   # medium-high
    "\033[38;5;46m",   # high - bright green
]
RESET = "\033[0m"


def _bucket(value: int, max_val: int) -> int:
    """Map a count to a 0-4 bucket."""
    if value == 0:
        return 0
    if max_val == 0:
        return 0
    ratio = value / max_val
    if ratio <= 0.25:
        return 1
    if ratio <= 0.5:
        return 2
    if ratio <= 0.75:
        return 3
    return 4


def render_calendar_heatmap(
    date_counts: Dict[date, int],
    weeks: int = 26,
    no_color: bool = False,
) -> str:
    """Render a GitHub-style calendar heatmap."""
    today = date.today()
    # Start from the most recent Sunday (end of week)
    end_date = today
    start_date = today - timedelta(weeks=weeks)

    # Find the Monday of the start week
    start_monday = start_date - timedelta(days=start_date.weekday())

    # Find max count for bucketing
    max_count = max(date_counts.values()) if date_counts else 1

    # Build month labels
    lines = []

    # Header with month names
    month_header = "      "
    current_month = None
    col = 0
    week_start = start_monday
    month_positions = []
    while week_start <= end_date:
        m = week_start.strftime("%b")
        if m != current_month:
            month_positions.append((col, m))
            current_month = m
        week_start += timedelta(days=7)
        col += 1

    # Build month label line
    month_line = "      "
    last_pos = 0
    for pos, name in month_positions:
        gap = pos - last_pos
        month_line += " " * gap + name
        last_pos = pos + len(name)
    lines.append(month_line)

    # Day labels
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    for dow in range(7):
        line = f"{day_names[dow]:>4}  "
        week_start = start_monday
        while week_start <= end_date:
            d = week_start + timedelta(days=dow)
            if d < start_date or d > end_date:
                line += " "
            else:
                count = date_counts.get(d, 0)
                bucket = _bucket(count, max_count)
                if no_color:
                    line += BLOCKS[bucket]
                else:
                    line += f"{ANSI_COLORS[bucket]}{BLOCKS[bucket]}{RESET}"
            week_start += timedelta(days=7)
        lines.append(line)

    # Legend
    lines.append("")
    if no_color:
        legend = "      Legend: (space)=0  ░=low  ▒=med  ▓=high  █=max"
    else:
        legend = "      Legend: "
        for i, block in enumerate(BLOCKS):
            legend += f"{ANSI_COLORS[i]}{block}{RESET} "
        legend += "(left=low, right=high)"
    lines.append(legend)

    return "\n".join(lines)


def render_hourly_heatmap(
    hour_day_counts: Dict[Tuple[int, int], int],
    no_color: bool = False,
) -> str:
    """Render an hour × day-of-week heatmap."""
    day_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    # Find max for bucketing
    max_count = max(hour_day_counts.values()) if hour_day_counts else 1

    lines = []

    # Header with hours
    header = "           "
    for h in range(24):
        header += f"{h:>3} "
    lines.append(header)

    # Separator
    lines.append("           " + "────" * 24)

    for dow in range(7):
        line = f"{day_names[dow]:>10} "
        for hour in range(24):
            count = hour_day_counts.get((dow, hour), 0)
            bucket = _bucket(count, max_count)
            if no_color:
                line += f" {BLOCKS[bucket]}  "
            else:
                line += f" {ANSI_COLORS[bucket]}{BLOCKS[bucket]}{RESET}  "
        lines.append(line)

    # Legend
    lines.append("")
    if no_color:
        legend = "           Legend: (space)=0  ░=low  ▒=med  ▓=high  █=max"
    else:
        legend = "           Legend: "
        for i, block in enumerate(BLOCKS):
            legend += f"{ANSI_COLORS[i]}{block}{RESET} "
        legend += "(left=low, right=high)"
    lines.append(legend)

    return "\n".join(lines)


def render_summary(date_counts: Dict[date, int], total_commits: int) -> str:
    """Render a summary stats section."""
    if not date_counts:
        return "No commits found."

    days_active = len(date_counts)
    avg_per_day = total_commits / days_active if days_active > 0 else 0
    max_day = max(date_counts, key=lambda d: date_counts[d])
    max_count = date_counts[max_day]

    # Find streak
    sorted_dates = sorted(date_counts.keys())
    current_streak = 0
    max_streak = 0
    prev = None
    for d in sorted_dates:
        if prev and (d - prev).days == 1:
            current_streak += 1
        else:
            current_streak = 1
        max_streak = max(max_streak, current_streak)
        prev = d

    lines = [
        f"  Total commits:  {total_commits}",
        f"  Active days:    {days_active}",
        f"  Avg per day:    {avg_per_day:.1f}",
        f"  Best day:       {max_day} ({max_count} commits)",
        f"  Longest streak: {max_streak} days",
    ]
    return "\n".join(lines)
