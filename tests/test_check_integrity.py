import json, tempfile, os
from scripts.check_integrity import validate_json_file, validate_skill_map, validate_srs_topics, validate_error_bank

def test_validate_json_file_with_valid_json():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    tmp.write('{"version": "1.0", "data": []}')
    tmp.close()

    try:
        errors = validate_json_file(tmp.name)
        assert len(errors) == 0
    finally:
        os.unlink(tmp.name)

def test_validate_json_file_with_invalid_json():
    tmp = tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False)
    tmp.write('{"version": "1.0" broken json}')
    tmp.close()

    try:
        errors = validate_json_file(tmp.name)
        assert len(errors) == 1
        assert "not valid JSON" in errors[0]
    finally:
        os.unlink(tmp.name)

def test_validate_skill_map_checks_required_fields():
    data = {"version": "1.0", "topics": {}, "vocabulary_themes": {}, "skills": {"reading": {}}, "phonemes": {}}
    errors = validate_skill_map(data)
    assert len(errors) == 0

def test_validate_skill_map_missing_fields():
    data = {"version": "1.0"}
    errors = validate_skill_map(data)
    assert len(errors) > 0

def test_validate_error_bank_checks_required_fields():
    data = {"version": "1.0", "errors": []}
    errors = validate_error_bank(data)
    assert len(errors) == 0

def test_validate_error_bank_with_error_entries():
    data = {"version": "1.0", "errors": [
        {"id": "err-001", "type": "Grammatical", "error_text": "test", "repeat_count": 1, "mentored": False}
    ]}
    errors = validate_error_bank(data)
    assert len(errors) == 0

def test_validate_srs_topics_valid():
    data = {"version": "1.0", "queue": [{"id": "G01", "next_review_date": "2026-06-01", "mastery": 2}]}
    errors = validate_srs_topics(data)
    assert len(errors) == 0
