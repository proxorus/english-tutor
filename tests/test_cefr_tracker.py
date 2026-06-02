import json, tempfile, os
from scripts.cefr_tracker import compute_average_mastery, get_current_cefr, get_phase_topics

def test_get_phase_topics_phase1():
    topics = get_phase_topics("Phase 1")
    assert "G01-present-simple" in topics or "G01" in topics
    assert "G10-prepositions-place" in topics or "G10" in topics
    assert "S06-paragraph-writing" in topics or "S06" in topics
    assert "G11-present-perfect-cont" not in topics and "G11" not in topics

def test_get_phase_topics_phase2():
    topics = get_phase_topics("Phase 2")
    assert "G11-present-perfect-cont" in topics or "G11" in topics
    assert "G20-relative-clauses" in topics or "G20" in topics
    assert "S13-listening-strategies" in topics or "S13" in topics

def test_get_phase_topics_phase3():
    topics = get_phase_topics("Phase 3")
    assert "G21-reported-speech" in topics or "G21" in topics
    assert "G30-discourse-markers" in topics or "G30" in topics
    assert "S20-conversation-strategies" in topics or "S20" in topics

def test_compute_average_mastery():
    skill_map = {
        "topics": {
            "G01-present-simple": {"mastery": 4},
            "G02-past-simple": {"mastery": 3},
            "G03-future-simple": {"mastery": 2},
        }
    }
    avg = compute_average_mastery(skill_map, ["G01", "G02"])
    assert avg == 3.5

def test_get_current_cefr():
    data = {"current_cefr": "B1", "cefr_goal": "B2"}
    assert get_current_cefr(data) == "B1"
