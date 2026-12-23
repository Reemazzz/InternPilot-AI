import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROGRESS_FILE = BASE_DIR / "progress.json"

def load_progress():
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}

def save_progress(progress):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)

def record_status(diary_date, status):
    progress = load_progress()
    progress[diary_date] = status
    save_progress(progress)
    print(f"Status recorded: {diary_date} - {status}")

def main():
    print("===== VTU ENTRY VERIFICATION =====")

    diary_date = input("Enter diary date (YYYY-MM-DD): ")
    print("1. Verified - Entry visible in portal")
    print("2. Pending - Not yet checked")
    print("3. Failed - Entry not saved")

    choice = input("Choose status (1/2/3): ")

    statuses = {
        "1": "Verified",
        "2": "Pending",
        "3": "Failed"
    }

    if choice in statuses:
        record_status(diary_date, statuses[choice])
    else:
        print("Invalid choice. No status recorded.")

if __name__ == "__main__":
    main()