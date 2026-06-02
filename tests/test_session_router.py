from scripts.session_router import get_session_type

def test_lesson_command():
    assert get_session_type("/lesson") == "lesson"

def test_speak_command():
    assert get_session_type("/speak") == "speak"

def test_write_command():
    assert get_session_type("/write") == "write"

def test_read_command():
    assert get_session_type("/read") == "read"

def test_listen_command():
    assert get_session_type("/listen") == "listen"

def test_vocab_command():
    assert get_session_type("/vocab") == "vocab"

def test_grammar_command():
    assert get_session_type("/grammar") == "grammar"

def test_unknown_command():
    assert get_session_type("/unknown") is None

def test_checkpoint_is_not_session():
    assert get_session_type("/checkpoint") is None
