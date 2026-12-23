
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

    return {}


def main():
    progress = load_progress()

    print("\n===== SUBMISSION STATUS MANAGER =====")

    diary_date = input("Enter diary date (YYYY-MM-DD): ").strip()

    try:
        date.fromisoformat(diary_date)
    except ValueError:
        print("Invalid date format.")
        return

    print("\n1. Submitted")
    print("2. Verified in VTU portal")
    print("3. Failed")
    print("4. Not submitted")

    choice = input("\nSelect status: ")

    statuses = {
        "1": "Submitted",
        "2": "Verified",
        "3": "Failed",
        "4": "Not Submitted"
    }

    if choice not in statuses:
        print("Invalid selection.")
        return

    if choice == "2":
        print("Only select Verified after confirming the portal entry.")

    progress[diary_date] = statuses[choice]

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)

    print("\nSubmission status updated successfully!")


if __name__ == "__main__":
    main()
