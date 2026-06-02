#!/usr/bin/env python3

import json, os, sys
from datetime import datetime

from scripts.check_schedule import count_lesson_sessions, get_last_session_date, count_extra_practice
from scripts.cefr_tracker import compute_average_mastery, get_current_cefr, PHASE_TOPICS, get_progress_recommendation
from scripts.vocab_stats import compute_vocab_stats, stats_to_markdown


def generate_report(state_dir):
    lines = []
    lines.append(f"# Progress Report \u2014 {datetime.now().strftime('%Y-%m-%d')}")
    lines.append("")

    session_count = count_lesson_sessions("sessions")
    last_date = get_last_session_date("sessions")
    extra = count_extra_practice("sessions")
    lines.append(f"**Lessons completed:** {session_count}")
    lines.append(f"**Last session:** {last_date or 'never'}")
    if extra:
        parts = [f"{k}: {v}" for k, v in extra.items()]
        lines.append(f"**Extra practice:** {', '.join(parts)}")
    lines.append("")

    cefr_path = os.path.join(state_dir, "cefr-log.json")
    if os.path.exists(cefr_path):
        with open(cefr_path) as f:
            cefr_data = json.load(f)
        current = get_current_cefr(cefr_data)
        lines.append(f"**Current CEFR:** {current}")
        lines.append(f"**Goal:** {cefr_data.get('cefr_goal', 'B2')}")
        lines.append("")

    skill_map_path = os.path.join(state_dir, "skill-map.json")
    if os.path.exists(skill_map_path):
        with open(skill_map_path) as f:
            skill_map = json.load(f)

        lines.append("## Phase Progress")
        lines.append("| Phase | Avg Mastery | Status |")
        lines.append("|-------|-------------|--------|")
        for phase_name, prefixes in PHASE_TOPICS.items():
            avg = compute_average_mastery(skill_map, prefixes)
            rec = get_progress_recommendation(avg)
            lines.append(f"| {phase_name} | {avg} | {rec} |")
        lines.append("")

        skills = skill_map.get("skills", {})
        lines.append("## Skills")
        lines.append("| Skill | Mastery |")
        lines.append("|-------|---------|")
        for skill_name, skill_data in skills.items():
            lines.append(f"| {skill_name} | {skill_data.get('mastery', 0)} |")
        lines.append("")

    vocab_path = os.path.join(state_dir, "srs-vocab.json")
    if os.path.exists(vocab_path):
        with open(vocab_path) as f:
            vocab_data = json.load(f)
        stats = compute_vocab_stats(vocab_data)
        lines.append(stats_to_markdown(stats))
        lines.append("")

    hw_path = os.path.join(state_dir, "homework.json")
    if os.path.exists(hw_path):
        with open(hw_path) as f:
            hw = json.load(f)
        current = hw.get("current", {})
        status = current.get("status")
        if status:
            lines.append(f"**Homework:** {status}")
            if current.get("description"):
                lines.append(f"*{current['description']}*")
        lines.append("")

    return "\n".join(lines)


def main():
    state_dir = "state"
    report = generate_report(state_dir)
    print(report)


if __name__ == "__main__":
    main()
