import os

def test_readme_exists():
    assert os.path.exists("README.md")

def test_readme_has_russian_content():
    with open("README.md") as f:
        content = f.read()
    assert "Привет" in content or "привет" in content

def test_readme_lists_commands():
    with open("README.md") as f:
        content = f.read()
    assert "/lesson" in content
    assert "/speak" in content
    assert "/write" in content
    assert "/read" in content

def test_readme_mentions_3_months():
    with open("README.md") as f:
        content = f.read()
    assert "3 месяц" in content or "12 недель" in content
