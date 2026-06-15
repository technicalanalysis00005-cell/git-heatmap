# git-heatmap

A lightweight CLI tool that visualizes your git commit activity as a terminal heatmap. See when you code most — by day of week, hour, and calendar date — rendered directly in your terminal with Unicode block characters and ANSI colors.

## Features

- **Calendar heatmap** — GitHub-style contribution grid for the past N weeks
- **Hour × Day heatmap** — see which hours and days you're most active
- **Color-coded** — uses ANSI 256-color for smooth gradient from cool (low) to hot (high)
- **Zero dependencies** — pure Python 3.8+, stdlib only
- **Works in any git repo** — just run `git-heatmap` from a repo root

## Installation

```bash
pip install git-heatmap
```

Or run directly:

```bash
python -m git_heatmap
```

## Usage

```bash
# Calendar heatmap for the past 6 months
git-heatmap

# Hour × Day activity matrix
git-heatmap --mode hourly

# Custom time range
git-heatmap --weeks 12

# Include all authors (default: current user)
git-heatmap --all-authors

# Plain text (no colors)
git-heatmap --no-color

# Specific author
git-heatmap --author "John Doe"
```

## Examples

### Calendar Heatmap (default)

```
        Jan       Feb       Mar       Apr       May       Jun
Mon  ░░░▓▓░░░░░░░░░░▓▓▓░░░░░░░░▓░░░░░░░░░▓▓░░░░░░░░▓▓▓▓░░
Tue  ░░▓▓▓▓░░░░░░░░▓▓▓▓▓░░░░░░▓▓▓░░░░░░▓▓▓▓░░░░░░▓▓▓▓▓▓░
Wed  ░░░▓▓░░░░░░░░░░▓▓▓░░░░░░░░▓▓░░░░░░░▓▓▓░░░░░░▓▓▓▓▓░░
Thu  ░░▓▓▓░░░░░░░░░▓▓▓▓░░░░░░░▓▓▓░░░░░░▓▓▓▓░░░░░▓▓▓▓▓▓░
Fri  ░░░▓░░░░░░░░░░░▓▓░░░░░░░░░▓░░░░░░░░▓▓░░░░░░░▓▓▓▓░░░
Sat  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
Sun  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░

Legend: ░ 0  ▒ 1-3  ▓ 4-7  █ 8+
```

### Hourly Heatmap

```
         00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23
Monday    ░  ░  ░  ░  ░  ░  ░  ░  ▒  ▓  ▓  ▓  ▒  ▒  ▓  ▓  ▓  ▒  ░  ░  ░  ░  ░  ░
Tuesday   ░  ░  ░  ░  ░  ░  ░  ░  ▒  ▓  █  ▓  ▒  ▒  ▓  ▓  ▓  ▒  ▒  ░  ░  ░  ░  ░
Wednesday ░  ░  ░  ░  ░  ░  ░  ░  ▒  ▓  ▓  ▓  ▒  ░  ▓  ▓  ▓  ▒  ░  ░  ░  ░  ░  ░
...
```

## How It Works

1. Runs `git log` in the current repository
2. Parses commit timestamps
3. Aggregates by day-of-week / hour / date
4. Renders a color-coded heatmap using Unicode blocks

## License

MIT
