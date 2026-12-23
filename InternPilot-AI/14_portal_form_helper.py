
import json
import tkinter as tk
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORT_FILE = BASE_DIR / "reports.json"
PROGRESS_FILE = BASE_DIR / "progress.json"



def copy_to_clipboard(value):
    import subprocess
    subprocess.run(
        "clip",
        input=str(value),
        text=True,
        check=True,
        shell=True
    )


def main():
    if not REPORT_FILE.exists():
        print("No reports found.")
        return

    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        reports = json.load(file)

    progress = {}
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            progress = json.load(file)

    if not isinstance(progress, dict):
        progress = {}

    pending = [
        report for report in reports
        if report.get("status") == "Approved - Ready for submission"
        and progress.get(report.get("date")) not in ("Submitted", "Verified")
    ]

    if not pending:
        print("No approved drafts are waiting for submission.")
        return

    print("\n===== APPROVED DIARY ENTRIES =====")
    for i, report in enumerate(pending, 1):
        print(f"{i}. {report['date']} - {report.get('topic', '')}")

    try:
        choice = int(input("\nSelect diary number: "))
        report = pending[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    fields = [
    ("Work Summary", report.get("work_summary", "")),
    ("Hours Worked", report.get("hours_worked", "")),
    ("Reference Links", report.get("reference_links", "")),
    ("Learnings / Outcomes", report.get("learnings", "")),
    ("Blockers / Risks", report.get("blockers", "")),
    ("Skills Used", report.get("skills_used", ""))
]

    print("\n===== PORTAL FORM ASSISTANT =====")
    print("Open the matching diary form in Chrome.")
    print("For each field, press Enter here, then paste with Ctrl+V.")
    print("Choose skills manually if the portal uses a dropdown.")

    for label, value in fields:
        print(f"\nNext field: {label}")
        input("Press Enter to copy this field...")
        copy_to_clipboard(value)
        print(f"{label} copied. Paste it into the portal.")

    print("\nAll fields copied. Review the portal form carefully.")
    print("Click Save yourself after checking every field.")


if __name__ == "__main__":
    main()
