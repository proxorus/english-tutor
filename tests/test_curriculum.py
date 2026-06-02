import json, os

def test_all_grammar_topics_have_theory():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    grammar_topics = [t for t in data["topics"] if t["id"].startswith("G")]
    missing = []
    for t in grammar_topics:
        path = f"curriculum/topics/{t['id']}/theory.md"
        if not os.path.exists(path):
            missing.append(t["id"])
    assert not missing, f"Missing theory.md for: {missing}"

def test_grammar_topic_ids():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    grammar_ids = [t["id"] for t in data["topics"] if t["id"].startswith("G")]
    assert len(grammar_ids) == 31, f"Expected 31 grammar topics, got {len(grammar_ids)}"

def test_grammar_prerequisites_exist():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    all_ids = {t["id"] for t in data["topics"]}
    for t in data["topics"]:
        if not t["id"].startswith("G"):
            continue
        for prereq in t["prerequisites"]:
            assert prereq in all_ids, f"{t['id']}: prerequisite {prereq} not found"
        for conn in t["connects_to"]:
            assert conn in all_ids, f"{t['id']}: connects_to {conn} not found"

def test_skill_topic_count():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    skill_ids = [t["id"] for t in data["topics"] if t["id"].startswith("S")]
    assert len(skill_ids) == 20, f"Expected 20 skill topics, got {len(skill_ids)}"

def test_all_grammar_topics_have_examples():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    grammar_topics = [t for t in data["topics"] if t["id"].startswith("G")]
    missing = []
    for t in grammar_topics:
        path = f"curriculum/topics/{t['id']}/examples.md"
        if not os.path.exists(path):
            missing.append(t["id"])
    assert not missing, f"Missing examples.md for: {missing}"

def test_total_topics_count():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    grammar_count = len([t for t in data["topics"] if t["id"].startswith("G")])
    skill_count = len([t for t in data["topics"] if t["id"].startswith("S")])
    assert grammar_count == 31, f"Expected 31 grammar, got {grammar_count}"
    assert skill_count == 20, f"Expected 20 skills, got {skill_count}"
    assert data["total_topics"] == 71, f"total_topics should be 71 (31G + 20S + 20V), got {data['total_topics']}"

def test_all_skill_topics_have_theory_and_examples():
    with open("curriculum/topics.json") as f:
        data = json.load(f)
    skill_topics = [t for t in data["topics"] if t["id"].startswith("S")]
    missing_theory = []
    missing_examples = []
    for t in skill_topics:
        if not os.path.exists(f"curriculum/topics/{t['id']}/theory.md"):
            missing_theory.append(t["id"])
        if not os.path.exists(f"curriculum/topics/{t['id']}/examples.md"):
            missing_examples.append(t["id"])
    assert not missing_theory, f"Missing theory.md: {missing_theory}"
    assert not missing_examples, f"Missing examples.md: {missing_examples}"
