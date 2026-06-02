import json, tempfile, os
from scripts.generate_dashboard import generate_report

def test_generate_report_with_empty_state():
    with tempfile.TemporaryDirectory() as tmpdir:
        skill_map = {"version": "1.0", "topics": {}, "vocabulary_themes": {}, "skills": {}, "phonemes": {}}
        with open(os.path.join(tmpdir, "skill-map.json"), "w") as f:
            json.dump(skill_map, f)

        cefr = {"version": "1.0", "entries": [], "current_cefr": "B1", "cefr_goal": "B2"}
        with open(os.path.join(tmpdir, "cefr-log.json"), "w") as f:
            json.dump(cefr, f)

        homework = {"version": "1.0", "current": {"status": None}, "history": []}
        with open(os.path.join(tmpdir, "homework.json"), "w") as f:
            json.dump(homework, f)

        report = generate_report(tmpdir)
        assert "B1" in report
        assert "Progress Report" in report
