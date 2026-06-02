import os

def test_curator_prompt_exists():
    assert os.path.exists(".opencode/agents/curator.md")

def test_curator_mentions_session_phases():
    with open(".opencode/agents/curator.md") as f:
        content = f.read()
    assert "warm-up" in content.lower() or "Warm-up" in content
    assert "wrap-up" in content.lower() or "Wrap-up" in content

def test_curator_mentions_delegation():
    with open(".opencode/agents/curator.md") as f:
        content = f.read()
    assert "Diagnostician" in content or "Teacher" in content or "Trainer" in content

def test_all_agent_prompts_exist():
    expected = [
        "curator.md", "diagnostician.md", "teacher.md", "trainer.md",
        "examiner.md", "mistake-mentor.md", "motivator.md", "pronunciation-coach.md",
        "grammar-agent.md", "vocabulary-agent.md", "writing-agent.md",
        "reading-agent.md", "listening-agent.md", "cultural-agent.md",
    ]
    for name in expected:
        path = f".opencode/agents/{name}"
        assert os.path.exists(path), f"Missing agent: {path}"

def test_wrappers_delegate_to_base():
    wrappers = ["grammar-agent.md", "vocabulary-agent.md", "writing-agent.md",
                "reading-agent.md", "listening-agent.md", "cultural-agent.md"]
    for name in wrappers:
        with open(f".opencode/agents/{name}") as f:
            content = f.read()
        assert "delegate" in content.lower() or "Teacher" in content or "Trainer" in content

def test_diagnostician_mentions_assessment():
    with open(".opencode/agents/diagnostician.md") as f:
        content = f.read()
    assert "diagnostic" in content.lower() or "assessment" in content.lower()

def test_diagnostician_mentions_cefr():
    with open(".opencode/agents/diagnostician.md") as f:
        content = f.read()
    assert "CEFR" in content or "B1" in content or "B2" in content

def test_teacher_mentions_theory_files():
    with open(".opencode/agents/teacher.md") as f:
        content = f.read()
    assert "theory.md" in content or "curriculum" in content

def test_teacher_mentions_one_concept_rule():
    with open(".opencode/agents/teacher.md") as f:
        content = f.read()
    assert "one concept" in content.lower()

def test_trainer_mentions_d1_d5():
    with open(".opencode/agents/trainer.md") as f:
        content = f.read()
    assert "D1" in content and "D5" in content

def test_examiner_mentions_pass_fail():
    with open(".opencode/agents/examiner.md") as f:
        content = f.read()
    assert "PASS" in content and "FAIL" in content

def test_examiner_mentions_tolerance():
    with open(".opencode/agents/examiner.md") as f:
        content = f.read()
    assert "tolerat" in content.lower()

def test_mistake_mentor_mentions_repeat_count():
    with open(".opencode/agents/mistake-mentor.md") as f:
        content = f.read()
    assert "repeat_count" in content

def test_motivator_has_milestones():
    with open(".opencode/agents/motivator.md") as f:
        content = f.read()
    assert "50" in content or "milestone" in content.lower()

def test_motivator_uses_russian():
    with open(".opencode/agents/motivator.md") as f:
        content = f.read()
    assert "слов" in content

def test_pronunciation_coach_uses_stt():
    with open(".opencode/agents/pronunciation-coach.md") as f:
        content = f.read()
    assert "__sttResult" in content or "SpeechRecognition" in content or "transcription" in content

def test_pronunciation_coach_phonemes_only():
    with open(".opencode/agents/pronunciation-coach.md") as f:
        content = f.read()
    assert "phoneme" in content.lower()
