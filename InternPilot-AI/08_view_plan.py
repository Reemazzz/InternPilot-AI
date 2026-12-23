import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PLAN_FILE = BASE_DIR / "planned_diaries.json"

def view_plan():
    print("\n========== 150-DAY DIARY PLAN ==========\n")

    if not PLAN_FILE.exists():
        print("Diary plan not found. Generate the plan first.")
        return

    try:
        with open(PLAN_FILE, "r", encoding="utf-8") as file:
            entries = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Unable to read the diary plan.")
        return

    if not entries:
        print("No planned entries found.")
        return

    print("Total planned entries:", len(entries))
    print("---------------------------------------")

    for index, entry in enumerate(entries, start=1):
        print(f"\nDay {index}")
        print("Date:", entry["date"])
        print("Topic:", entry["topic"])
        print("Status:", entry["status"])
        print("---------------------------------------")

if __name__ == "__main__":
    view_plan()