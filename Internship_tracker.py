import csv
import os

applications = []
file_name = "data/applications.csv"


def load_applications():
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                applications.append(row)


def save_applications():
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["company", "position", "status"]
        )
        writer.writeheader()
        writer.writerows(applications)


def add_application():
    company = input("Enter company name: ")
    position = input("Enter position: ")
    status = input("Enter application status: ")

    application = {
        "company": company,
        "position": position,
        "status": status
    }

    applications.append(application)
    save_applications()
    print("Application added!")


def view_applications():
    if not applications:
        print("No applications found.")
    else:
        for app in applications:
            print(app["company"], "-", app["position"], "-", app["status"])


def search_applications():
    company = input("Enter company to search: ")

    for app in applications:
        if company.lower() in app["company"].lower():
            print(app)


def main():
    load_applications()

    while True:
        print("\nInternship Application Tracker")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Applications")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_application()
        elif choice == "2":
            view_applications()
        elif choice == "3":
            search_applications()
        elif choice == "4":
            save_applications()
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
