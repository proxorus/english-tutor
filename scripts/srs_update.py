#!/usr/bin/env python3

import json
import sys
from datetime import datetime, timedelta


def load_json(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def calculate_sm2(repentances, easiness_factor, quality, previous_interval=0):
    """SM-2 algorithm implementation."""
    if quality < 3:
        return {
            "interval_days": 1,
            "easiness_factor": easiness_factor,
            "repentances": 0
        }

    new_ef = easiness_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    if new_ef < 1.3:
        new_ef = 1.3

    new_repentances = repentances + 1

    if new_repentances == 1:
        interval = 1
    elif new_repentances == 2:
        interval = 6
    else:
        interval = int(round(previous_interval * easiness_factor))

    return {
        "interval_days": interval,
        "easiness_factor": round(new_ef, 2),
        "repentances": new_repentances
    }


def cmd_due(filepath):
    """Return list of items that are due for review (next_review_date <= today)."""
    data = load_json(filepath)
    today = datetime.now().strftime("%Y-%m-%d")
    queue = data.get("queue", [])
    due = []
    for item in queue:
        if item.get("next_review_date") and item["next_review_date"] <= today:
            due.append(item)
    return due


def cmd_schedule(filepath, item_id, quality):
    """Schedule a topic after review. If quality is None, initial scheduling (first time)."""
    data = load_json(filepath)
    queue = data.get("queue", [])

    existing = None
    for item in queue:
        if item["id"] == item_id:
            existing = item
            break

    today = datetime.now().strftime("%Y-%m-%d")

    if existing is None:
        new_item = {
            "id": item_id,
            "next_review_date": None,
            "repentances": 0,
            "easiness_factor": 2.5,
            "mastery": 0,
            "last_review_date": None,
            "interval_days": 0
        }
        if quality is not None:
            result = calculate_sm2(0, 2.5, quality)
            new_item["interval_days"] = result["interval_days"]
            new_item["easiness_factor"] = result["easiness_factor"]
            new_item["repentances"] = result["repentances"]
            new_item["mastery"] = min(5, quality)
            new_item["last_review_date"] = today
            new_item["next_review_date"] = (datetime.now() + timedelta(days=result["interval_days"])).strftime("%Y-%m-%d")
        queue.append(new_item)
    else:
        result = calculate_sm2(
            existing["repentances"],
            existing["easiness_factor"],
            quality,
            previous_interval=existing.get("interval_days", 0)
        )
        existing["interval_days"] = result["interval_days"]
        existing["easiness_factor"] = result["easiness_factor"]
        existing["repentances"] = result["repentances"]
        existing["mastery"] = min(5, quality)
        existing["last_review_date"] = today
        existing["next_review_date"] = (datetime.now() + timedelta(days=result["interval_days"])).strftime("%Y-%m-%d")

    data["queue"] = queue
    data["last_updated"] = today
    save_json(filepath, data)
    return existing if existing else new_item


VOCAB_FORMATS = ["ru_en", "en_ru", "gap_fill", "example"]


def _create_new_vocab_entry(word, translation, grammar_topics=None):
    return {
        "word": word,
        "translation": translation,
        "interval_days": 1,
        "easiness_factor": 2.5,
        "next_review_date": None,
        "last_score": None,
        "review_count": 0,
        "weakest_format": None,
        "format_scores": {fmt: None for fmt in VOCAB_FORMATS},
        "recommended_grammar_topics": grammar_topics or []
    }


def _update_weakest_format(entry):
    """After every 4 complete cycles, recalculate weakest format."""
    scores = entry.get("format_scores", {})
    filled_scores = {k: v for k, v in scores.items() if v is not None}

    if len(filled_scores) < 4:
        return

    worst_format = min(filled_scores, key=filled_scores.get)
    entry["weakest_format"] = worst_format


def cmd_schedule_vocab(filepath, group_id, word, translation=None, quality=None, format_type=None, grammar_topics=None):
    """Schedule a vocabulary word for review."""
    data = load_json(filepath)
    groups = data.get("groups", {})

    if group_id not in groups:
        groups[group_id] = {}

    today = datetime.now().strftime("%Y-%m-%d")
    existing = groups[group_id].get(word)

    if existing is None:
        entry = _create_new_vocab_entry(word, translation, grammar_topics)
        if quality is not None:
            result = calculate_sm2(0, 2.5, quality)
            entry["interval_days"] = result["interval_days"]
            entry["easiness_factor"] = result["easiness_factor"]
            entry["last_score"] = quality
            entry["review_count"] = 1
            entry["next_review_date"] = (datetime.now() + timedelta(days=result["interval_days"])).strftime("%Y-%m-%d")
            if format_type and format_type in entry["format_scores"]:
                entry["format_scores"][format_type] = quality
        groups[group_id][word] = entry
    else:
        if quality is not None:
            result = calculate_sm2(
                existing.get("repentances", existing.get("review_count", 0)),
                existing["easiness_factor"],
                quality,
                previous_interval=existing.get("interval_days", 1)
            )
            existing["interval_days"] = result["interval_days"]
            existing["easiness_factor"] = result["easiness_factor"]
            existing["review_count"] = existing.get("review_count", 0) + 1
            existing["last_score"] = quality
            existing["next_review_date"] = (datetime.now() + timedelta(days=result["interval_days"])).strftime("%Y-%m-%d")
            if format_type and format_type in existing["format_scores"]:
                existing["format_scores"][format_type] = quality
            _update_weakest_format(existing)

    data["groups"] = groups
    data["last_updated"] = today
    save_json(filepath, data)
    return groups[group_id].get(word)


ARCHIVE_TRIGGER_MASTERY = 5
ARCHIVE_TRIGGER_REVIEWS = 10


def cmd_archive_vocab(vocab_filepath, archive_filepath):
    """Move mastered words (mastery>=5 and review_count>=10) to archive."""
    vocab_data = load_json(vocab_filepath)
    archive_data = load_json(archive_filepath)

    groups = vocab_data.get("groups", {})
    archived_words = archive_data.get("words", {})

    archived_count = 0
    skipped_count = 0

    for group_id, words in list(groups.items()):
        for word_id, entry in list(words.items()):
            mastery = entry.get("mastery", 0) or entry.get("last_score", 0)
            review_count = entry.get("review_count", 0)

            if mastery >= ARCHIVE_TRIGGER_MASTERY and review_count >= ARCHIVE_TRIGGER_REVIEWS:
                if group_id not in archived_words:
                    archived_words[group_id] = {}

                archived_words[group_id][word_id] = {
                    "word": entry["word"],
                    "translation": entry.get("translation", ""),
                    "archived_from": entry.get("last_review_date", datetime.now().strftime("%Y-%m-%d")),
                    "final_mastery": mastery,
                    "total_reviews": review_count
                }
                del groups[group_id][word_id]
                archived_count += 1
            else:
                skipped_count += 1

    vocab_data["groups"] = groups
    vocab_data["last_updated"] = datetime.now().strftime("%Y-%m-%d")
    archive_data["words"] = archived_words
    archive_data["archived_at"] = datetime.now().strftime("%Y-%m-%d")

    save_json(vocab_filepath, vocab_data)
    save_json(archive_filepath, archive_data)

    return {"archived": archived_count, "skipped": skipped_count}


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 scripts/srs_update.py <command> [args] --file <topics|vocab>")
        sys.exit(1)

    command = sys.argv[1]

    filepath = "state/srs-topics.json"
    if "--file" in sys.argv:
        idx = sys.argv.index("--file")
        if idx + 1 >= len(sys.argv):
            print("Error: --file requires an argument (topics|vocab)")
            sys.exit(1)
        file_type = sys.argv[idx + 1]
        if file_type == "topics":
            filepath = "state/srs-topics.json"
        elif file_type == "vocab":
            filepath = "state/srs-vocab.json"
        else:
            print(f"Error: unknown file type '{file_type}'. Use 'topics' or 'vocab'.")
            sys.exit(1)

    is_vocab = filepath.endswith("srs-vocab.json")

    if command == "due":
        items = cmd_due(filepath)
        print(json.dumps(items, indent=2, ensure_ascii=False))
    elif command == "schedule":
        if is_vocab:
            if len(sys.argv) < 5:
                print("Usage: python3 scripts/srs_update.py schedule <group_id> <word> --file vocab")
                sys.exit(1)
            group_id = sys.argv[2]
            word = sys.argv[3]
            translation = None
            grammar_topics = None
            if "--translation" in sys.argv:
                idx = sys.argv.index("--translation")
                translation = sys.argv[idx + 1]
            if "--grammar-topics" in sys.argv:
                idx = sys.argv.index("--grammar-topics")
                grammar_topics = sys.argv[idx + 1].split(",")
            cmd_schedule_vocab(filepath, group_id, word, translation=translation, grammar_topics=grammar_topics)
            print(f"Scheduled word '{word}' in {group_id}")
        else:
            if len(sys.argv) < 5:
                print("Usage: python3 scripts/srs_update.py schedule <id> --file topics")
                sys.exit(1)
            item_id = sys.argv[2]
            cmd_schedule(filepath, item_id, quality=None)
            print(f"Scheduled {item_id}")
    elif command == "review":
        if is_vocab:
            if len(sys.argv) < 6:
                print("Usage: python3 scripts/srs_update.py review <group_id> <word> <quality> --file vocab [--format <type>]")
                sys.exit(1)
            group_id = sys.argv[2]
            word = sys.argv[3]
            quality = int(sys.argv[4])
            format_type = None
            if "--format" in sys.argv:
                idx = sys.argv.index("--format")
                format_type = sys.argv[idx + 1]
            cmd_schedule_vocab(filepath, group_id, word, quality=quality, format_type=format_type)
            print(f"Reviewed word '{word}', quality={quality}")
        else:
            if len(sys.argv) < 5:
                print("Usage: python3 scripts/srs_update.py review <id> <quality> --file topics")
                sys.exit(1)
            item_id = sys.argv[2]
            quality = int(sys.argv[3])
            cmd_schedule(filepath, item_id, quality=quality)
            print(f"Reviewed {item_id}, quality={quality}")
    elif command == "archive":
        if is_vocab:
            archive_path = "state/srs-vocab-archive.json"
            result = cmd_archive_vocab(filepath, archive_path)
            print(f"Archived: {result['archived']} words, Skipped: {result['skipped']} words")
        else:
            print("Archive command is only valid for --file vocab")
            sys.exit(1)
    else:
        print(f"Error: unknown command '{command}'")
        sys.exit(1)


if __name__ == "__main__":
    main()
