import os, json

import re

THEORY_TEMPLATE = """# {code}: {title}

## Core Rule
Добавьте основное правило на русском языке.

## Examples
- Example 1
- Example 2

## Common Pitfalls for Russian Speakers
- Pitfall 1
- Pitfall 2

## CEFR: {cefr}
"""

def short_code(topic_id):
    """Extract short code from topic ID. E.g. 'G02-past-simple' → 'G02', 'G01c-simple-vs-continuous' → 'G01c'."""
    m = re.match(r"([A-Z]\d+c?)", topic_id)
    return m.group(1) if m else topic_id

with open("curriculum/topics.json") as f:
    data = json.load(f)

grammar_topics = [t for t in data["topics"] if t["id"].startswith("G")]
for t in grammar_topics:
    topic_dir = f"curriculum/topics/{t['id']}"
    os.makedirs(topic_dir, exist_ok=True)
    theory_path = f"{topic_dir}/theory.md"
    if not os.path.exists(theory_path):
        with open(theory_path, "w") as f:
            f.write(THEORY_TEMPLATE.format(code=short_code(t["id"]), title=t["title"], cefr=t["cefr"]))
        print(f"Created: {theory_path}")
    else:
        print(f"Skipped (exists): {theory_path}")
