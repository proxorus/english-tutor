import os, json, re

with open("curriculum/topics.json") as f:
    data = json.load(f)

grammar_topics = [t for t in data["topics"] if t["id"].startswith("G")]
for t in grammar_topics:
    topic_dir = f"curriculum/topics/{t['id']}"
    os.makedirs(topic_dir, exist_ok=True)
    path = f"{topic_dir}/examples.md"
    if not os.path.exists(path):
        code = re.match(r"^([A-Z]\d+c?)", t["id"]).group(1)
        with open(path, "w") as f:
            f.write(f"# {code}: {t['title']} — Exercises\n\n## D1 (Fill-in-the-blank)\n1. ___ (answer: ___)\n\n## D2 (Transformation)\n1. ___ → ___\n\n## D3 (Error Correction)\n1. ___ → ___\n\n## D4 (Production)\n1. Write 2-3 sentences using {t['title']}.\n\n## D5 (Extended Production)\nWrite 4-5 sentences using {t['title']} in a short paragraph.\n")
        print(f"Created: {path}")
    else:
        print(f"Skipped (exists): {path}")
