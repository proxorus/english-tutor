import json, tempfile, os
from scripts.vocab_stats import compute_vocab_stats

def test_compute_vocab_stats_empty():
    data = {"version": "1.0", "groups": {}}
    stats = compute_vocab_stats(data)
    assert stats["total"] == 0

def test_compute_vocab_stats_with_words():
    data = {
        "version": "1.0",
        "groups": {
            "V01-daily-life": {
                "routine": {"word": "routine", "mastery": 5, "review_count": 12, "interval_days": 30, "last_score": 5},
                "chore": {"word": "chore", "mastery": 3, "review_count": 5, "interval_days": 6, "last_score": 3},
            },
            "V02-food-drink": {
                "recipe": {"word": "recipe", "mastery": 1, "review_count": 2, "interval_days": 1, "last_score": 1},
            }
        }
    }
    stats = compute_vocab_stats(data)
    assert stats["total"] == 3
    assert stats["mastered"] == 1  # mastery >= 4
    assert stats["overdue"] == 0
    assert len(stats["by_theme"]) == 2
    assert stats["by_theme"]["V01-daily-life"] == 2
