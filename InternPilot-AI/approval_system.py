def review_entry(entry):
    while True:
        print("\n========== DIARY ENTRY REVIEW ==========")

        print("Date:", entry["date"])
        print("Work Summary:", entry["work_summary"])
        print("Hours Worked:", entry["hours_worked"])
        print("Learnings:", entry["learnings"])
        print("Skills:", entry["skills_used"])
        print("References:", entry["reference_links"])
        print("Blockers:", entry["blockers"])

        print("\n1. Approve")
        print("2. Edit")
        print("3. Skip")

        choice = input("\nYour decision: ")

        if choice == "1":
            return "Approved"

        elif choice == "2":
            print("\nEnter updated information.")

            entry["work_summary"] = input("Work Summary: ")
            entry["hours_worked"] = input("Actual Hours: ")
            entry["learnings"] = input("Learnings: ")
            entry["skills_used"] = input("Skills Used: ")
            entry["reference_links"] = input("Reference Links: ")
            entry["blockers"] = input("Blockers: ")

        elif choice == "3":
            return "Skipped"

        else:
            print("Invalid choice. Try again.")