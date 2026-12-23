import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORT_FILE = BASE_DIR / "reports.json"

def check_duplicate(diary_date):
    if not REPORT_FILE.exists():
        return False

    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        entries = json.load(file)

    for entry in entries:
        if entry.get("date") == diary_date:
            return True

    return False

def main():
    print("===== VTU DUPLICATE CHECKER =====")

    diary_date = input("Enter diary date (YYYY-MM-DD): ")

    if check_duplicate(diary_date):
        print("WARNING: A draft already exists for this date.")
    else:
        print("No draft found for this date.")

if __name__ == "__main__":
    main()