import json
from pathlib import Path
from datetime import datetime
from approval_system import review_entry
from project_config import load_config

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "reports.json"

def create_entry():
    print("\n===== VTU INTERNSHIP DIARY GENERATOR =====")

    diary_date = input("Diary date (YYYY-MM-DD): ")

    try:
        datetime.strptime(diary_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return None

    entry = {
        "date": diary_date,
        "internship": load_config()["internship"]["role"],
        "work_summary": input("What work did you actually complete? "),
        "hours_worked": input("Actual hours worked: "),
        "learnings": input("What did you learn? "),
        "skills_used": input("Which skills did you use? "),
        "reference_links": input("Reference links (if any): "),
        "blockers": input("Any blockers? "),
        "status": "Draft"
    }

    return entry

def main():
    entry = create_entry()

    if entry is None:
        return

    if OUTPUT_FILE.exists():
        with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
            entries = json.load(file)
    else:
        entries = []

    if any(item.get("date") == entry["date"] for item in entries):
        print("A draft already exists for this date.")
        return

    decision = review_entry(entry)

    if decision == "Approved":
        entry["status"] = "Approved - Ready for submission"
        entries.append(entry)

        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            json.dump(entries, file, indent=4)

        print("\nApproved draft saved successfully!")

    elif decision == "Skipped":
        print("\nEntry skipped. Nothing was saved.")

if __name__ == "__main__":
    main()