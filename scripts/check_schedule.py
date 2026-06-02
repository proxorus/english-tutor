#!/usr/bin/env python3

import json, os, re
from datetime import datetime, timedelta
from collections import Counter


SESSION_FOLDER_RE = re.compile(r"\d{4}-\d{2}-\d{2}-lesson-\d+")


def count_lesson_sessions(sessions_dir):
    if not os.path.isdir(sessions_dir):
        return 0
    count = 0
    for entry in os.listdir(sessions_dir):
        if SESSION_FOLDER_RE.match(entry):
            count += 1
    return count


def get_last_session_date(sessions_dir):
    if not os.path.isdir(sessions_dir):
        return None
    dates = []
    for entry in os.listdir(sessions_dir):
        m = SESSION_FOLDER_RE.match(entry)
        if m:
            dates.append(entry[:10])
    return max(dates) if dates else None


def get_overdue_items(queue, today):
    due = []
    for item in queue:
        nrd = item.get("next_review_date")
        if nrd and nrd <= today:
            due.append(item)
    return due


def check_gap_days(last_session_date):
    if last_session_date is None:
        return None
    last = datetime.strptime(last_session_date, "%Y-%m-%d")
    return (datetime.now() - last).days


def count_extra_practice(sessions_dir):
    if not os.path.isdir(sessions_dir):
        return {}
    counts = Counter()
    extra_re = re.compile(r"\d{4}-\d{2}-\d{2}-(speak|write|read|listen|vocab|grammar)-\d+")
    for entry in os.listdir(sessions_dir):
        m = extra_re.match(entry)
        if m:
            counts[m.group(1)] += 1
    return dict(counts)


def main():
    import sys
    sessions_dir = "sessions"

    if len(sys.argv) > 1:
        sessions_dir = sys.argv[1]

    lesson_count = count_lesson_sessions(sessions_dir)
    last_date = get_last_session_date(sessions_dir)
    gap_days = check_gap_days(last_date)
    extra = count_extra_practice(sessions_dir)

    print(f"Lesson sessions completed: {lesson_count}")
    print(f"Last session date: {last_date or 'never'}")
    if gap_days is not None:
        print(f"Days since last session: {gap_days}")
        if gap_days > 7:
            print("WARNING: Gap > 7 days — recovery session recommended")

    if extra:
        parts = [f"{k}: {v}" for k, v in extra.items()]
        print(f"Extra practice: {', '.join(parts)}")

    if os.path.exists("state/srs-topics.json"):
        with open("state/srs-topics.json") as f:
            srs_data = json.load(f)
        overdue = get_overdue_items(srs_data.get("queue", []), datetime.now().strftime("%Y-%m-%d"))
        print(f"Overdue SRS topics: {len(overdue)}")


if __name__ == "__main__":
    main()
