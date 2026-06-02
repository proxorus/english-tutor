#!/usr/bin/env python3

import json, os, sys


PHASE_TOPICS = {
    "Phase 1": (
        [f"G{i:02d}" for i in range(1, 11)] + ["G01c"] +
        [f"S{i:02d}" for i in range(1, 7)]
    ),
    "Phase 2": (
        [f"G{i:02d}" for i in range(11, 21)] +
        [f"S{i:02d}" for i in range(7, 14)]
    ),
    "Phase 3": (
        [f"G{i:02d}" for i in range(21, 31)] +
        [f"S{i:02d}" for i in range(14, 21)]
    ),
}


def get_phase_topics(phase_name):
    return PHASE_TOPICS.get(phase_name, [])


def compute_average_mastery(skill_map, topic_prefixes):
    topics = skill_map.get("topics", {})
    scores = []
    for topic_id, topic_data in topics.items():
        for prefix in topic_prefixes:
            if topic_id.startswith(prefix) or topic_id == prefix:
                mastery = topic_data.get("mastery", 0)
                scores.append(mastery)
                break
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def get_current_cefr(cefr_data):
    return cefr_data.get("current_cefr", "unknown")


def get_progress_recommendation(avg_mastery):
    if avg_mastery >= 4.0:
        return "ready_to_advance"
    elif avg_mastery >= 3.0:
        return "on_track"
    elif avg_mastery >= 2.0:
        return "needs_review"
    else:
        return "needs_attention"


def main():
    if not os.path.exists("state/skill-map.json") or not os.path.exists("state/cefr-log.json"):
        print("Error: state files not found. Run from project root.")
        sys.exit(1)

    with open("state/skill-map.json") as f:
        skill_map = json.load(f)
    with open("state/cefr-log.json") as f:
        cefr_data = json.load(f)

    current = get_current_cefr(cefr_data)
    print(f"Current CEFR: {current}")
    print(f"CEFR Goal: {cefr_data.get('cefr_goal', 'unknown')}")
    print()

    for phase_name, prefixes in PHASE_TOPICS.items():
        avg = compute_average_mastery(skill_map, prefixes)
        rec = get_progress_recommendation(avg)
        print(f"{phase_name}: avg mastery = {avg} \u2014 {rec}")

    all_prefixes = []
    for p in PHASE_TOPICS.values():
        all_prefixes.extend(p)
    overall = compute_average_mastery(skill_map, all_prefixes)
    print(f"\nOverall average mastery: {overall}")


if __name__ == "__main__":
    main()
