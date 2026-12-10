# IS 3020 Final Project

## Student and Project Information

- Student name: Michael Padtha
- GitHub username: Mpadtha123
- Project title: Internship Application & Follow-Up Tracker

## Application Purpose

This application helps students organize and manage their
internship and job applications. I chose this project because
keeping track of applications, interviews, and follow-up dates
can become difficult when applying to multiple companies.

## How to Run the Application

1. Open the project in PyCharm.
2. Open Internship_tracker.py.
3. Right-click the file and select Run.
4. Select an option from the numbered menu.
5. Select option 7 to save and exit.

No external Python packages are required.

## Application Features

- Add internship and job applications.
- View saved applications.
- Search by company name or position.
- Update application statuses.
- Delete applications with confirmation.
- Calculate application totals and status percentages.
- Display upcoming and overdue follow-up dates.
- Automatically save and load CSV data.
- Handle invalid inputs and common file errors.

## Python Concepts Used

- Functions
- Lists and dictionaries
- If, elif, and else statements
- For and while loops
- CSV file reading and writing
- Try and except error handling
- Input validation
- Date calculations
- Comments and docstrings

## Data Storage

Application records are stored in data/applications.csv.

Each record contains four fields:

- Company name
- Position
- Application status
- Follow-up date

The program automatically creates the CSV file if needed.
Saved applications remain available between sessions.
The included records are sample data for demonstration.

## Testing Results

The application was manually tested in PyCharm.

| Test | Result |
| --- | --- |
| Load existing records | Passed |
| Add application | Passed |
| View applications | Passed |
| Search applications | Passed |
| Update status | Passed |
| Calculate statistics | Passed |
| Delete application | Passed |
| Invalid menu selection | Passed |
| Save and exit | Passed |

The application completed testing with exit code 0.
File error handling and invalid date validation were
implemented but have not been fully tested.

## AI Usage

ChatGPT assisted with the initial working version and
subsequent improvements to the application. Additional
details are documented in AI_USAGE.md.
