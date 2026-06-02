import os

def test_template_directory_exists():
    assert os.path.isdir("sessions/_template")

def test_all_templates_exist():
    expected = ["summary.md", "transcript.md", "tasks.md", "grading.md", "homework.md", "progress.md"]
    for name in expected:
        path = f"sessions/_template/{name}"
        assert os.path.exists(path), f"Missing template: {path}"
        assert os.path.isfile(path), f"Not a file: {path}"

def test_summary_has_required_sections():
    with open("sessions/_template/summary.md") as f:
        content = f.read()
    assert "Topic" in content
    assert "Phases completed" in content

def test_transcript_has_required_sections():
    with open("sessions/_template/transcript.md") as f:
        content = f.read()
    assert "Explanation" in content or "Teacher" in content
    assert "Analogies used" in content

def test_tasks_has_difficulty_tracking():
    with open("sessions/_template/tasks.md") as f:
        content = f.read()
    assert "D1" in content or "difficulty" in content.lower()

def test_grading_has_verdict_format():
    with open("sessions/_template/grading.md") as f:
        content = f.read()
    assert "PASS" in content or "FAIL" in content

def test_progress_has_phase_tracking():
    with open("sessions/_template/progress.md") as f:
        content = f.read()
    assert "Phase" in content
