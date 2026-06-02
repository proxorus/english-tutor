#!/usr/bin/env python3

import json
import sys
from datetime import datetime, timedelta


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
