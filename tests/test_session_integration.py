"""Integration: session creation + schedule checking work together."""

import os, tempfile
from scripts.create_session import create_session_folder
from scripts.check_schedule import count_lesson_sessions, count_extra_practice


def test_create_then_count_lesson():
    with tempfile.TemporaryDirectory() as tmpdir:
        template_dir = os.path.join(tmpdir, "_template")
        os.makedirs(template_dir)
        with open(os.path.join(template_dir, "summary.md"), "w") as f:
            f.write("# test\n")

        folder = create_session_folder(tmpdir, template_dir, "lesson")
        assert count_lesson_sessions(tmpdir) == 1

        create_session_folder(tmpdir, template_dir, "lesson")
        assert count_lesson_sessions(tmpdir) == 2


def test_create_then_count_extra_practice():
    with tempfile.TemporaryDirectory() as tmpdir:
        template_dir = os.path.join(tmpdir, "_template")
        os.makedirs(template_dir)
        with open(os.path.join(template_dir, "summary.md"), "w") as f:
            f.write("# test\n")

        create_session_folder(tmpdir, template_dir, "speak")
        create_session_folder(tmpdir, template_dir, "write")

        extra = count_extra_practice(tmpdir)
        assert extra.get("speak") == 1
        assert extra.get("write") == 1
