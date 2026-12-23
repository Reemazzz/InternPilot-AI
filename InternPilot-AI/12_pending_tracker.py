
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

REPORT_FILE = BASE_DIR / "reports.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_json(path, default):
    if not path.exists():
        return default

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def show_pending():
    reports = load_json(REPORT_FILE, [])
    progress = load_json(PROGRESS_FILE, {})

    if isinstance(progress, list):
        progress = {
            item["date"]: item.get("status", "Pending")
            for item in progress
            if isinstance(item, dict) and "date" in item
        }

    print("\n===== PENDING SUBMISSION TRACKER =====")

    pending_count = 0

    for report in reports:
        diary_date = report.get("date")
        status = report.get("status", "Draft")

        portal_status = progress.get(diary_date, "Not Verified")

        if status.startswith("Approved") and portal_status != "Verified":
            pending_count += 1

            print("\nDate:", diary_date)
            print("Topic:", report.get("topic", "Not specified"))
            print("Status:", status)
            print("Portal:", portal_status)

    print("\nTotal pending approved drafts:", pending_count)


if __name__ == "__main__":
    show_pending()

