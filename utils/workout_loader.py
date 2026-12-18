import json
from pathlib import Path


WORKOUT_FILE = Path(__file__).resolve().parents[1] / "data" / "workouts.json"


def load_workouts():
    with WORKOUT_FILE.open(encoding="utf-8") as source:
        workouts = json.load(source)
    for workout in workouts.values():
        workout["exercises"].sort(key=lambda exercise: exercise["order"])
    return workouts


def set_count(exercise, limit=None):
    return min(exercise["sets"], limit) if limit is not None else exercise["sets"]
