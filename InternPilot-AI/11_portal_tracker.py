
import json
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_progress():
    if not PROGRESS_FILE.exists():
        return {}

    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        return data

    if isinstance(data, list):
        return {
            item["date"]: item.get("status", "Pending")
            for item in data
            if isinstance(item, dict) and "date" in item
        }

    return {}


def main():
    progress = load_progress()

    print("\n===== VTU PORTAL ENTRY TRACKER =====")
    print("Enter confirmed existing portal dates.")
    print("Type done when finished.\n")

    while True:
        diary_date = input("Portal entry date (YYYY-MM-DD): ").strip()

        if diary_date.lower() == "done":
            break

        try:
            date.fromisoformat(diary_date)
        except ValueError:
            print("Invalid date. Try YYYY-MM-DD.")
            continue

        progress[diary_date] = "Verified"
        print("Recorded:", diary_date)

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)

    print("\nVerification records saved.")
    print("Total verified dates:", len(progress))


if __name__ == "__main__":
    main()
