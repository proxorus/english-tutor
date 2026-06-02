import json, os, tempfile
from datetime import datetime, timedelta
from scripts.srs_update import cmd_schedule_vocab


def test_schedule_new_word():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump({"version": "1.0", "groups": {}}, tmp)
    tmp.close()

    try:
        cmd_schedule_vocab(tmp.name, "V01-daily-life", "routine", translation="распорядок", quality=None, format_type="ru_en")
        data = json.load(open(tmp.name))
        assert "V01-daily-life" in data["groups"]
        assert "routine" in data["groups"]["V01-daily-life"]
        assert data["groups"]["V01-daily-life"]["routine"]["translation"] == "распорядок"
        assert data["groups"]["V01-daily-life"]["routine"]["interval_days"] == 1
    finally:
        os.unlink(tmp.name)


def test_schedule_word_with_grammar_topics():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    json.dump({"version": "1.0", "groups": {}}, tmp)
    tmp.close()

    try:
        cmd_schedule_vocab(tmp.name, "V01-daily-life", "routine", translation="распорядок", quality=None, grammar_topics=["G01-present-simple"])
        data = json.load(open(tmp.name))
        assert data["groups"]["V01-daily-life"]["routine"]["recommended_grammar_topics"] == ["G01-present-simple"]
    finally:
        os.unlink(tmp.name)


def test_review_word_updates_format_score():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    word_data = {
        "word": "routine", "translation": "распорядок", "interval_days": 1,
        "easiness_factor": 2.5, "next_review_date": None, "last_score": None,
        "review_count": 0, "weakest_format": None,
        "format_scores": {"ru_en": None, "en_ru": None, "gap_fill": None, "example": None},
        "recommended_grammar_topics": []
    }
    json.dump({"version": "1.0", "groups": {"V01-daily-life": {"routine": word_data}}}, tmp)
    tmp.close()

    try:
        cmd_schedule_vocab(tmp.name, "V01-daily-life", "routine", quality=4, format_type="ru_en")
        data = json.load(open(tmp.name))
        word = data["groups"]["V01-daily-life"]["routine"]
        assert word["format_scores"]["ru_en"] == 4
        assert word["review_count"] == 1
        assert word["last_score"] == 4
    finally:
        os.unlink(tmp.name)
