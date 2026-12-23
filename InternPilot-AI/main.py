
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent


def run_program(filename):
    program = BASE_DIR / filename

    if not program.exists():
        print("Program not found:", filename)
        return

    print(f"\nStarting {filename}...\n")
    subprocess.run([sys.executable, str(program)], cwd=BASE_DIR)


def main():
    while True:
        print("\n================================")
        print("     VTU DIARY AUTOMATION AGENT")
        print("================================")
        print("1. Generate Date Tracker")
        print("2. Prepare Diary Entry")
        print("3. Check Duplicate Entry")
        print("4. Record Entry Verification")
        print("5. Generate 150-Day Diary Plan")
        print("6. View 150-Day Diary Plan")
        print("7. Build Daily Report from Plan")
        print("8. View Progress Dashboard")
        print("9. Update Portal Entry Tracker")
        print("10. View Pending Submissions")
        print("11. Manage Submission Status")
        print("12. Exit")
        print("14. Assist with VTU Portal Form")
        print("15. Automatic VTU Diary Form Filler")
        print("16. Review and Approve All Diary Drafts")
        choice = input("\nEnter your choice: ")

        if choice == "1":
            run_program("02_make_dates.py")
        elif choice == "2":
            run_program("03_report_generator.py")
        elif choice == "3":
            run_program("04_duplicate_checker.py")
        elif choice == "4":
            run_program("05_verification.py")
        elif choice == "5":
            run_program("07_diary_planner.py")
        elif choice == "6":
            run_program("08_view_plan.py")
        elif choice == "7":
            run_program("09_daily_report_builder.py")
        elif choice == "8":
            run_program("10_progress_dashboard.py")
        elif choice == "9":
            run_program("11_portal_tracker.py")
        elif choice == "10":
            run_program("12_pending_tracker.py")
        elif choice == "11":
            run_program("13_submission_manager.py")
        elif choice == "12":
            print("Agent closed. Goodbye!")
            break
        elif choice == "14":
            run_program("14_portal_form_helper.py")
        elif choice == "15":
            run_program("15_auto_form_filler.py")
        elif choice == "16":
            run_program("16_bulk_draft_reviewer.py")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
