import os, json, re

with open("curriculum/topics.json") as f:
    data = json.load(f)

skill_topics = [t for t in data["topics"] if t["id"].startswith("S")]
for t in skill_topics:
    topic_dir = f"curriculum/topics/{t['id']}"
    os.makedirs(topic_dir, exist_ok=True)

    code = re.match(r"^([A-Z]\d+c?)", t["id"]).group(1)

    theory_path = f"{topic_dir}/theory.md"
    if not os.path.exists(theory_path):
        with open(theory_path, "w") as f:
            f.write(f"# {code}: {t['title']}\n\n## Core Rule\n\n## CEFR: {t['cefr']}\n")
        print(f"Created: {theory_path}")
    else:
        print(f"Skipped (exists): {theory_path}")

    examples_path = f"{topic_dir}/examples.md"
    if not os.path.exists(examples_path):
        with open(examples_path, "w") as f:
            f.write(f"# {code}: {t['title']} — Exercises\n\n## D1 (Recognition)\n\n## D2 (Application)\n\n## D3 (Analysis)\n\n## D4 (Production)\n\n## D5 (Extended Production)\n")
        print(f"Created: {examples_path}")
    else:
        print(f"Skipped (exists): {examples_path}")
