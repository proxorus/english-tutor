import json, os

def test_skill_map_is_valid_json():
    with open("state/skill-map.json") as f:
        data = json.load(f)
    assert "version" in data
    assert "topics" in data
    assert "skills" in data
    assert "phonemes" in data

def test_srs_topics_is_valid_json():
    with open("state/srs-topics.json") as f:
        data = json.load(f)
    assert "version" in data

def test_srs_vocab_is_valid_json():
    with open("state/srs-vocab.json") as f:
        data = json.load(f)
    assert "version" in data

def test_srs_vocab_archive_is_valid_json():
    with open("state/srs-vocab-archive.json") as f:
        data = json.load(f)
    assert "version" in data

def test_error_bank_is_valid_json():
    with open("state/error-bank.json") as f:
        data = json.load(f)
    assert "version" in data
    assert "errors" in data

def test_cefr_log_is_valid_json():
    with open("state/cefr-log.json") as f:
        data = json.load(f)
    assert "version" in data
    assert "current_cefr" in data

def test_homework_is_valid_json():
    with open("state/homework.json") as f:
        data = json.load(f)
    assert "version" in data
    assert "current" in data

def test_profile_exists():
    assert os.path.exists("state/profile.md")

def test_plan_exists():
    assert os.path.exists("state/plan.md")
