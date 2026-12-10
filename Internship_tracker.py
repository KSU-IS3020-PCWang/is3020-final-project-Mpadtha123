import csv
import os
from datetime import datetime

# Store application data in a CSV file inside the data folder.
file_name = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data",
    "applications.csv"
)

applications = []
fields = ["company", "position", "status", "follow_up"]
statuses = ["Applied", "Interviewing", "Offer", "Rejected", "Withdrawn"]


def load_applications():
    """Load previously saved applications from the CSV file."""
    applications.clear()

    if not os.path.exists(file_name):
        return True

    try:
        with open(file_name, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                applications.append({
                    "company": row.get("company", ""),
                    "position": row.get("position", ""),
                    "status": row.get("status", "Applied"),
                    "follow_up": row.get("follow_up", "")
                })
        return True

    except (OSError, csv.Error, UnicodeError) as error:
        print("Unable to load applications:", error)
        return False


def save_applications():
    """Save the current application list to the CSV file."""
    try:
        os.makedirs(os.path.dirname(file_name), exist_ok=True)

        with open(file_name, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(applications)

        return True

    except (OSError, csv.Error) as error:
        print("Unable to save applications:", error)
        return False


def choose_status():
    """Display available statuses and validate the user's selection."""
    for number, status in enumerate(statuses, start=1):
        print(f"{number}. {status}")

    while True:
        try:
            choice = int(input("Select status: "))

            if 1 <= choice <= len(statuses):
                return statuses[choice - 1]

            print("Please select a valid status.")

        except ValueError:
            print("Please enter a number.")


def add_application():
    """Collect and save information about a new application."""
    company = input("Enter company name: ").strip()
    position = input("Enter position: ").strip()

    if not company or not position:
        print("Company and position cannot be empty.")
        return

    status = choose_status()

    while True:
        follow_up = input(
            "Follow-up date (YYYY-MM-DD or leave blank): "
        ).strip()

        if not follow_up:
            break

        try:
            datetime.strptime(follow_up, "%Y-%m-%d")
            break
        except ValueError:
            print("Please enter a valid date.")

    application = {
        "company": company,
        "position": position,
        "status": status,
        "follow_up": follow_up
    }

    applications.append(application)

    if save_applications():
        print("Application added successfully!")
    else:
        applications.pop()


def view_applications():
    """Display all applications with numbered records."""
    if not applications:
        print("No applications found.")
        return

    print("\n--- Saved Applications ---")

    for number, app in enumerate(applications, start=1):
        follow_up = app["follow_up"] or "Not scheduled"

        print(f"\n{number}. {app['company']}")
        print(f"   Position: {app['position']}")
        print(f"   Status: {app['status']}")
        print(f"   Follow-up: {follow_up}")


def search_applications():
    """Search applications by company or position."""
    search = input("Enter company or position: ").strip().lower()

    if not search:
        print("Search cannot be empty.")
        return

    found = False

    for app in applications:
        if (search in app["company"].lower()
                or search in app["position"].lower()):

            print(
                f"{app['company']} | "
                f"{app['position']} | "
                f"{app['status']}"
            )
            found = True

    if not found:
        print("No matching applications found.")


def update_status():
    """Update the status of an existing application."""
    if not applications:
        print("No applications to update.")
        return

    view_applications()

    try:
        number = int(input("\nEnter application number: "))

        if 1 <= number <= len(applications):
            old_status = applications[number - 1]["status"]
            applications[number - 1]["status"] = choose_status()

            if save_applications():
                print("Status updated successfully!")
            else:
                applications[number - 1]["status"] = old_status
        else:
            print("Invalid application number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_application():
    """Remove an application after receiving confirmation."""
    if not applications:
        print("No applications to delete.")
        return

    view_applications()

    try:
        number = int(input("\nEnter application number: "))

        if 1 <= number <= len(applications):
            confirm = input("Confirm deletion (y/n): ").lower()

            if confirm == "y":
                removed = applications.pop(number - 1)

                if save_applications():
                    print(removed["company"], "application deleted.")
                else:
                    applications.insert(number - 1, removed)
            else:
                print("Deletion cancelled.")
        else:
            print("Invalid application number.")

    except ValueError:
        print("Please enter a valid number.")


def view_statistics():
    """Calculate application totals and status percentages."""
    total = len(applications)

    print("\n--- Application Statistics ---")
    print("Total applications:", total)

    if total == 0:
        return

    # Count applications in each status category.
    counts = {}

    for app in applications:
        status = app["status"]
        counts[status] = counts.get(status, 0) + 1

    for status, count in counts.items():
        percentage = count / total * 100
        print(f"{status}: {count} ({percentage:.1f}%)")

    print("\n--- Upcoming and Overdue Follow-Ups ---")

    today = datetime.today().date()
    found = False

    for app in applications:
        if app["follow_up"] and app["status"] in [
            "Applied", "Interviewing"
        ]:
            try:
                date = datetime.strptime(
                    app["follow_up"], "%Y-%m-%d"
                ).date()

                days = (date - today).days

                if days < 0:
                    message = f"{abs(days)} day(s) overdue"
                elif days == 0:
                    message = "Due today"
                else:
                    message = f"Due in {days} day(s)"

                print(f"{app['company']}: {message}")
                found = True

            except ValueError:
                print(app["company"], "- Invalid follow-up date")

    if not found:
        print("No scheduled follow-ups.")


def main():
    """Run the application menu until the user chooses to exit."""
    if not load_applications():
        return

    while True:
        print("\n====================================")
        print(" Internship Application Tracker")
        print("====================================")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Applications")
        print("4. Update Status")
        print("5. Delete Application")
        print("6. View Statistics and Follow-Ups")
        print("7. Save and Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            add_application()
        elif choice == "2":
            view_applications()
        elif choice == "3":
            search_applications()
        elif choice == "4":
            update_status()
        elif choice == "5":
            delete_application()
        elif choice == "6":
            view_statistics()
        elif choice == "7":
            if save_applications():
                print("Applications saved. Goodbye!")
                break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()

