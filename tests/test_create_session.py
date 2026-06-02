import os, tempfile, shutil
from scripts.create_session import get_next_session_number, create_session_folder

def test_get_next_session_number_with_no_existing():
    with tempfile.TemporaryDirectory() as tmpdir:
        num = get_next_session_number(tmpdir, "lesson")
        assert num == 1

def test_get_next_session_number_with_existing():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.makedirs(os.path.join(tmpdir, "2026-06-01-lesson-01"))
        os.makedirs(os.path.join(tmpdir, "2026-06-02-lesson-02"))
        num = get_next_session_number(tmpdir, "lesson")
        assert num == 3

def test_get_next_session_number_resets_per_type():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.makedirs(os.path.join(tmpdir, "2026-06-01-lesson-01"))
        os.makedirs(os.path.join(tmpdir, "2026-06-02-speak-01"))
        num = get_next_session_number(tmpdir, "lesson")
        assert num == 2
        num_speak = get_next_session_number(tmpdir, "speak")
        assert num_speak == 2

def test_create_session_folder_copies_templates():
    with tempfile.TemporaryDirectory() as tmpdir:
        template_dir = os.path.join(tmpdir, "_template")
        os.makedirs(template_dir)
        for name in ["summary.md", "transcript.md", "tasks.md"]:
            with open(os.path.join(template_dir, name), "w") as f:
                f.write(f"# {name}\n")

        sessions_dir = tmpdir
        folder_name = create_session_folder(sessions_dir, template_dir, "lesson")

        assert os.path.isdir(os.path.join(sessions_dir, folder_name))
        for name in ["summary.md", "transcript.md", "tasks.md"]:
            assert os.path.exists(os.path.join(sessions_dir, folder_name, name))
