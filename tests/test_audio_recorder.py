import os

def test_index_html_exists():
    assert os.path.exists("curriculum/audio-recorder/index.html")

def test_index_html_contains_recording_button():
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert "Start Recording" in content or "startRecording" in content

def test_index_html_contains_send_result():
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert "Send Result" in content or "sendResult" in content

def test_index_html_uses_speech_recognition():
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert "SpeechRecognition" in content or "webkitSpeechRecognition" in content

def test_index_html_sets_window_stt_result():
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert "window.__sttResult" in content
