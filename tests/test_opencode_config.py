import json

def test_opencode_has_default_agent():
    with open("opencode.json") as f:
        config = json.load(f)
    assert config.get("default_agent") == "curator"

def test_opencode_has_commands():
    with open("opencode.json") as f:
        config = json.load(f)
    assert "commands" in config
