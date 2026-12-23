
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

PLAN_FILE = BASE_DIR / "planned_diaries.json"
REPORT_FILE = BASE_DIR / "reports.json"
PROGRESS_FILE = BASE_DIR / "progress.json"


def load_json(path, default):
    if not path.exists():
        return default

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def show_dashboard():
    plans = load_json(PLAN_FILE, [])
    reports = load_json(REPORT_FILE, [])
    progress = load_json(PROGRESS_FILE, {})

    if isinstance(progress, list):
        progress = {
            item["date"]: item.get("status", "Pending")
            for item in progress
            if isinstance(item, dict) and "date" in item
        }

    if not isinstance(progress, dict):
        progress = {}

    approved = sum(
        1 for r in reports
        if r.get("status", "").startswith("Approved")
    )

    submitted = sum(
        1 for status in progress.values()
        if status == "Submitted"
    )

    verified = sum(
        1 for status in progress.values()
        if status == "Verified"
    )

    failed = sum(
        1 for status in progress.values()
        if status == "Failed"
    )

    print("\n================================")
    print("       VTU DIARY DASHBOARD")
    print("================================")
    print("Total planned dates:", len(plans))
    print("Saved local reports:", len(reports))
    print("Approved drafts:", approved)
    print("Submitted entries:", submitted)
    print("Verified portal entries:", verified)
    print("Failed submissions:", failed)
    print("================================")


if __name__ == "__main__":
    show_dashboard()
