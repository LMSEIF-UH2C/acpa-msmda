"""Dated publisher evidence for exact store identities and roles.
No catalogue admission or classroom/session cost verification is inferred.
"""
from urllib.parse import urlsplit
import re

OBSERVED_ON = "2026-11-30"
RECORDS = {
    "1462277793": {
        "source": "https://alphaprogression.com/en/blog/alpha-progression-guide",
        "roles": {
            "F03": ("unknown", "indirect", "individual_measurements"),
            "F10": ("free_scope", "specific", "individual_logging_csv"),
            "F05": ("free_scope", "specific", "individual_manual_training"),
            "F01": ("free_scope", "indirect", "individual_manual_training"),
            "F04": ("free_scope", "indirect", "exercise_videos"),
        },
    },
    "1448144846": {
        "source": "https://apps.apple.com/us/app/interval-timer-x-workout-timer/id1448144846",
        "roles": {
            "F05": ("unknown", "specific", "basic_intervals"),
            "F06": ("unknown", "indirect", "basic_intervals"),
            "F10": ("unknown", "indirect", "timer_history"),
            "F01": ("unknown", "indirect", "timer_history"),
        },
    },
    "1490334045": {
        "source": "https://onform.com/pricing/",
        "roles": {
            "F04": ("paid_plan_trial", "specific", "teacher_video_plan"),
            "F07": ("paid_plan_trial", "specific", "teacher_video_plan"),
            "F14": ("paid_plan_trial", "specific", "teacher_video_plan"),
            "F10": ("paid_plan_trial", "indirect", "teacher_video_plan"),
        },
    },
    "596598472": {
        "source": "https://coachnow.com/pricing",
        "roles": {
            "F04": ("paid_plan_trial", "specific", "coach_video_plan"),
            "F07": ("paid_plan_trial", "specific", "coach_video_plan"),
            "F14": ("paid_plan_trial", "specific", "coach_video_plan"),
            "F10": ("paid_plan_trial", "indirect", "coach_video_plan"),
        },
    },
}

def role_evidence(url, role):
    parsed = urlsplit(url or "")
    match = re.search(r"/id(\d+)(?:/|$)", parsed.path)
    record = RECORDS.get(match.group(1)) if parsed.hostname == "apps.apple.com" and match else None
    if not record or role not in record["roles"]:
        return {"cost": "unknown", "fit": "unknown"}
    cost, fit, scope = record["roles"][role]
    return {"cost": cost, "fit": fit, "scope": scope, "source": record["source"], "observed_on": OBSERVED_ON}

def cost_priority(record):
    return {"free_scope": 0, "unknown": 1, "paid_plan_trial": 2}.get(record.get("cost"), 1)

def fit_priority(record):
    return {"specific": 0, "indirect": 1, "unknown": 2}.get(record.get("fit"), 2)
