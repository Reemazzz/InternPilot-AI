
import json
from pathlib import Path
from approval_system import review_entry

BASE_DIR = Path(__file__).resolve().parent
REPORT_FILE = BASE_DIR / "reports.json"


def load_reports():
    if not REPORT_FILE.exists():
        return []

    with open(REPORT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_reports(reports):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(reports, file, indent=4, ensure_ascii=False)


def main():
    reports = load_reports()

    if not isinstance(reports, list):
        print("Invalid reports.json format.")
        return

    pending = [
        report for report in reports
        if report.get("status") == "Draft - Needs Review"
    ]

    if not pending:
        print("\nNo drafts need review.")
        return

    print("\n======================================")
    print("       BULK DIARY DRAFT REVIEW")
    print("======================================")
    print("Drafts awaiting review:", len(pending))

    approved_count = 0
    skipped_count = 0

    for index, report in enumerate(pending, 1):
        print("\n--------------------------------------")
        print(f"Reviewing draft {index} of {len(pending)}")
        print("Date:", report.get("date"))
        print("Topic:", report.get("topic"))

        print("\nCheck that the suggested content and hours")
        print("accurately reflect the work you actually completed.")

        decision = review_entry(report)

        if decision == "Approved":
            report["status"] = "Approved - Ready for submission"
            approved_count += 1
            print("\nDraft approved.")

        else:
            report["status"] = "Draft - Needs Review"
            skipped_count += 1
            print("\nDraft left for later review.")

        # Save after each reviewed draft
        save_reports(reports)

    print("\n======================================")
    print("          REVIEW SUMMARY")
    print("======================================")
    print("Approved:", approved_count)
    print("Skipped:", skipped_count)
    print("Total reviewed:", approved_count + skipped_count)
    print("\nApproved drafts are now available in Option 15.")


if __name__ == "__main__":
    main()
