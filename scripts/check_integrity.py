#!/usr/bin/env python3

import json, os, sys
from datetime import datetime, timedelta


STATE_FILES = {
    "state/skill-map.json": ["version", "topics", "vocabulary_themes", "skills", "phonemes"],
    "state/srs-topics.json": ["version", "queue"],
    "state/srs-vocab.json": ["version", "groups"],
    "state/srs-vocab-archive.json": ["version", "words"],
    "state/error-bank.json": ["version", "errors"],
    "state/cefr-log.json": ["version", "entries", "current_cefr", "cefr_goal"],
    "state/homework.json": ["version", "current", "history"],
}


def validate_json_file(filepath):
    errors = []
    try:
        with open(filepath) as f:
            json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"{filepath}: not valid JSON — {e}")
    except FileNotFoundError:
        errors.append(f"{filepath}: file not found")
    return errors


def validate_skill_map(data):
    errors = []
    for field in ["version", "topics", "vocabulary_themes", "skills", "phonemes"]:
        if field not in data:
            errors.append(f"skill-map.json: missing field '{field}'")
    if "reading" not in data.get("skills", {}):
        errors.append("skill-map.json: skills must include 'reading'")
    return errors


def validate_srs_topics(data):
    errors = []
    if "queue" not in data:
        errors.append("srs-topics.json: missing 'queue'")
    else:
        for item in data["queue"]:
            if "id" not in item:
                errors.append("srs-topics.json: queue item missing 'id'")
            if "next_review_date" not in item:
                errors.append("srs-topics.json: queue item missing 'next_review_date'")
    return errors


def validate_error_bank(data):
    errors = []
    if "errors" not in data:
        errors.append("error-bank.json: missing 'errors'")
    else:
        for i, err in enumerate(data["errors"]):
            for field in ["id", "type", "error_text", "repeat_count", "mentored"]:
                if field not in err:
                    errors.append(f"error-bank.json: error[{i}] missing '{field}'")
    return errors


def check_error_bank_cleanup(data):
    errors = data.get("errors", [])
    cleanup_count = 0
    for err in errors:
        if err.get("mentored") and err.get("date"):
            err_date = datetime.strptime(err["date"], "%Y-%m-%d")
            if datetime.now() - err_date > timedelta(days=30):
                cleanup_count += 1
    return cleanup_count


def main():
    all_errors = []

    for filepath, required_fields in STATE_FILES.items():
        all_errors.extend(validate_json_file(filepath))

        if os.path.exists(filepath):
            with open(filepath) as f:
                data = json.load(f)

            if "skill-map" in filepath:
                all_errors.extend(validate_skill_map(data))
            elif "srs-topics" in filepath:
                all_errors.extend(validate_srs_topics(data))
            elif "error-bank" in filepath:
                all_errors.extend(validate_error_bank(data))
                cleanup = check_error_bank_cleanup(data)
                if cleanup > 0:
                    print(f"NOTE: {cleanup} error(s) eligible for cleanup (mentored + >30 days old)")

    if all_errors:
        print("INTEGRITY ERRORS:")
        for err in all_errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("All state files valid.")
        sys.exit(0)


if __name__ == "__main__":
    main()
