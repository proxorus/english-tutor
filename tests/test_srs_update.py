from scripts.srs_update import calculate_sm2

def test_sm2_perfect_score_resets_interval():
    result = calculate_sm2(0, 2.5, 5)
    assert result["interval_days"] == 1
    assert result["easiness_factor"] == 2.6

def test_sm2_good_score_increases_interval():
    r1 = calculate_sm2(0, 2.5, 4)
    assert r1["interval_days"] == 1
    assert r1["easiness_factor"] == 2.5

    r2 = calculate_sm2(1, 2.5, 4)
    assert r2["interval_days"] == 6
    assert r2["easiness_factor"] == 2.5

def test_sm2_low_score_resets_interval():
    result = calculate_sm2(5, 2.5, 2)
    assert result["interval_days"] == 1
    assert result["easiness_factor"] == 2.5

def test_sm2_minimum_easiness_factor():
    result = calculate_sm2(3, 1.3, 1)
    assert result["easiness_factor"] == 1.3

def test_sm2_score_below_3_resets():
    result = calculate_sm2(6, 2.5, 1)
    assert result["interval_days"] == 1
    assert result["repentances"] == 0

def test_sm2_third_repetition_uses_previous_interval():
    r1 = calculate_sm2(0, 2.5, 4)
    assert r1["interval_days"] == 1
    r2 = calculate_sm2(1, 2.5, 4, previous_interval=1)
    assert r2["interval_days"] == 6
    r3 = calculate_sm2(2, 2.5, 4, previous_interval=6)
    assert r3["interval_days"] == 15
    assert r3["easiness_factor"] == 2.5


import json, os, tempfile
from datetime import datetime, timedelta
from scripts.srs_update import cmd_due

def test_cmd_due_returns_overdue_items():
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    data = {
        "version": "1.0",
        "queue": [
            {"id": "G01-present-simple", "next_review_date": yesterday, "mastery": 1},
            {"id": "G02-past-simple", "next_review_date": today, "mastery": 2},
            {"id": "G03-future-simple", "next_review_date": None, "mastery": 0},
        ]
    }

    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump(data, tmp)
    tmp.close()

    try:
        result = cmd_due(tmp.name)
        ids = [item["id"] for item in result]
        assert "G01-present-simple" in ids
        assert "G02-past-simple" in ids
        assert "G03-future-simple" not in ids
    finally:
        os.unlink(tmp.name)


from scripts.srs_update import cmd_schedule

def test_cmd_schedule_adds_new_item():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump({"version": "1.0", "queue": []}, tmp)
    tmp.close()

    try:
        cmd_schedule(tmp.name, "G01-present-simple", quality=None)
        data = json.load(open(tmp.name))
        assert len(data["queue"]) == 1
        assert data["queue"][0]["id"] == "G01-present-simple"
        assert data["queue"][0]["next_review_date"] is None
        assert data["queue"][0]["repentances"] == 0
    finally:
        os.unlink(tmp.name)

def test_cmd_schedule_updates_existing_item():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump({
        "version": "1.0",
        "queue": [{"id": "G01-present-simple", "next_review_date": "2026-06-01", "repentances": 2, "easiness_factor": 2.5, "mastery": 3, "interval_days": 6}]
    }, tmp)
    tmp.close()

    try:
        cmd_schedule(tmp.name, "G01-present-simple", quality=4)
        data = json.load(open(tmp.name))
        assert len(data["queue"]) == 1
        assert data["queue"][0]["repentances"] == 3
        assert data["queue"][0]["mastery"] == 4
    finally:
        os.unlink(tmp.name)


from scripts.srs_update import cmd_archive_vocab

def test_archive_moves_mastered_words():
    vocab_tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    archive_tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)

    mastered_word = {"word": "routine", "translation": "распорядок", "mastery": 5, "review_count": 12, "interval_days": 30}
    not_mastered = {"word": "assignment", "translation": "задание", "mastery": 3, "review_count": 5, "interval_days": 5}

    json.dump({"version": "1.0", "groups": {"V01-daily-life": {"routine": mastered_word, "assignment": not_mastered}}}, vocab_tmp)
    vocab_tmp.close()

    json.dump({"version": "1.0", "description": "", "archived_at": None, "words": {}}, archive_tmp)
    archive_tmp.close()

    try:
        result = cmd_archive_vocab(vocab_tmp.name, archive_tmp.name)
        assert result["archived"] == 1
        assert result["skipped"] == 1

        vocab_data = json.load(open(vocab_tmp.name))
        assert "routine" not in vocab_data["groups"]["V01-daily-life"]
        assert "assignment" in vocab_data["groups"]["V01-daily-life"]

        archive_data = json.load(open(archive_tmp.name))
        assert "routine" in archive_data["words"]["V01-daily-life"]
        assert archive_data["words"]["V01-daily-life"]["routine"]["final_mastery"] == 5
    finally:
        os.unlink(vocab_tmp.name)
        os.unlink(archive_tmp.name)
