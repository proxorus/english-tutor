"""Integration contract for Pronunciation Coach + audio-recorder page.

The Pronunciation Coach agent opens this page via chrome-devtools and
interacts with it as follows:

1. Page navigation:
   chrome-devtools_navigate_page(url="file:///.../curriculum/audio-recorder/index.html")

2. Fill prompt:
   The page shows a #prompt div. Coach sets the target text by:
   chrome-devtools_evaluate_script(
     function: "() => document.getElementById('prompt').innerText = 'Read this sentence'"
   )

3. Start recording:
   chrome-devtools_click(uid="btn-record")

4. Student reads into microphone, browser transcribes.

5. Stop recording:
   chrome-devtools_click(uid="btn-stop")

6. Read result:
   chrome-devtools_evaluate_script(
     function: "() => window.__sttResult"
   )
   Returns the transcribed string or null if no result sent.

This test verifies the HTML structure supports this contract.
"""

def test_stt_contract_elements_exist():
    import os
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert 'id="prompt"' in content
    assert 'id="transcript"' in content
    assert 'id="btn-record"' in content
    assert 'id="btn-stop"' in content
    assert 'id="btn-send"' in content
    assert 'window.__sttResult' in content

def test_stt_contract_button_ids_match():
    """The button IDs must match what Pronunciation Coach uses for click()."""
    import os
    with open("curriculum/audio-recorder/index.html") as f:
        content = f.read()
    assert 'btn-record' in content
    assert 'btn-stop' in content
    assert 'btn-send' in content
