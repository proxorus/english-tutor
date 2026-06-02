#!/usr/bin/env python3

import json, os, sys
from datetime import datetime


def compute_vocab_stats(vocab_data):
    groups = vocab_data.get("groups", {})

    total = 0
    mastered = 0
    overdue = 0
    by_theme = {}
    intervals = []

    today = datetime.now().strftime("%Y-%m-%d")

    for group_id, words in groups.items():
        count = 0
        for word_id, entry in words.items():
            total += 1
            count += 1

            mastery = entry.get("mastery", 0) or entry.get("last_score", 0)
            if mastery >= 4:
                mastered += 1

            nrd = entry.get("next_review_date")
            if nrd and nrd <= today:
                overdue += 1

            intervals.append(entry.get("interval_days", 0))

        if count > 0:
            by_theme[group_id] = count

    avg_interval = round(sum(intervals) / len(intervals), 1) if intervals else 0.0

    return {
        "total": total,
        "mastered": mastered,
        "overdue": overdue,
        "by_theme": by_theme,
        "avg_interval_days": avg_interval,
    }


def stats_to_markdown(stats):
    lines = ["## Vocabulary Statistics", "", f"| Metric | Value |", f"|--------|-------|"]
    lines.append(f"| Total words | {stats['total']} |")
    lines.append(f"| Mastered (≥4) | {stats['mastered']} |")
    lines.append(f"| Overdue | {stats['overdue']} |")
    lines.append(f"| Avg interval | {stats['avg_interval_days']} days |")
    lines.append("")
    lines.append("### By Theme")
    lines.append("| Theme | Words |")
    lines.append("|-------|-------|")
    for theme, count in sorted(stats["by_theme"].items()):
        lines.append(f"| {theme} | {count} |")
    return "\n".join(lines)


def main():
    if not os.path.exists("state/srs-vocab.json"):
        print("Error: state/srs-vocab.json not found")
        sys.exit(1)

    with open("state/srs-vocab.json") as f:
        data = json.load(f)

    stats = compute_vocab_stats(data)
    print(stats_to_markdown(stats))


if __name__ == "__main__":
    main()
