import json, tempfile, os
from datetime import datetime, timedelta
from scripts.check_schedule import count_lesson_sessions, get_last_session_date, get_overdue_items

def test_count_lesson_sessions_counts_only_lesson_folders():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.makedirs(os.path.join(tmpdir, "2026-06-01-lesson-01"))
        os.makedirs(os.path.join(tmpdir, "2026-06-02-speak-01"))
        os.makedirs(os.path.join(tmpdir, "2026-06-03-lesson-02"))
        os.makedirs(os.path.join(tmpdir, "2026-06-04-write-01"))

        count = count_lesson_sessions(tmpdir)
        assert count == 2, f"Expected 2, got {count}"

def test_get_last_session_date_from_folders():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.makedirs(os.path.join(tmpdir, "2026-06-01-lesson-01"))
        os.makedirs(os.path.join(tmpdir, "2026-06-03-lesson-02"))

        last = get_last_session_date(tmpdir)
        assert last == "2026-06-03", f"Expected 2026-06-03, got {last}"

def test_get_last_session_date_empty():
    with tempfile.TemporaryDirectory() as tmpdir:
        last = get_last_session_date(tmpdir)
        assert last is None

def test_get_overdue_items_from_srs():
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    data = {"version": "1.0", "queue": [
        {"id": "G01", "next_review_date": yesterday, "mastery": 2},
        {"id": "G02", "next_review_date": today, "mastery": 3},
        {"id": "G03", "next_review_date": None, "mastery": 0},
    ]}

    overdue = get_overdue_items(data["queue"], today)
    assert len(overdue) == 2
    assert overdue[0]["id"] == "G01"
