import json
import os

BASE_DIR = os.path.abspath("./data/reports")


def save_report(filename: str, data: dict) -> str:
    os.makedirs(BASE_DIR, exist_ok=True)
    target = os.path.join(BASE_DIR, f"{filename}.json")
    with open(target, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return target


def load_report(filename: str) -> dict:
    target = os.path.join(BASE_DIR, f"{filename}.json")
    with open(target, "r", encoding="utf-8") as f:
        return json.load(f)

