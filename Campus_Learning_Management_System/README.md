# Campus Learning Management System (CLMS)

A modular, menu-driven Python project demonstrating Object-Oriented Programming.

## Requirements

- Python 3.9 or later
- No third-party packages are required

## Project structure

```text
Campus_Learning_Management_System/
├── main.py
├── user.py
├── student.py
├── faculty.py
├── administrator.py
├── course.py
├── academic.py
├── utilities.py
├── users.json
├── courses.json
├── academic_records.json
└── README.md
```

## Run the project

Open a terminal in this directory and run:

```bash
python main.py
```

On some systems, use `python3 main.py`.

## First login

On the first run, the application creates a default administrator:

- Email: `admin@clms.edu`
- Password: `Admin@123`

Log in and change the default password from the administrator menu.

Students can register from the main menu. The administrator can create Faculty and Student accounts. Faculty members can create courses after logging in.

## Features

- User login and role-specific dashboards
- Student self-registration
- Administrator management of student/faculty accounts
- Course creation, catalogue, enrollment and withdrawal
- Attendance recording and percentage calculation
- Assignment creation, submission and grading
- Automatic grade calculation
- Campus announcements
- JSON persistence between program runs
- Input validation and exception handling

## OOP concepts demonstrated

| Concept | Where it is demonstrated |
|---|---|
| Abstraction | `User` is an abstract class using `ABC` and `@abstractmethod` |
| Encapsulation | `User` has protected (`_name`, `_active`) and private (`__email`, `__password_hash`) members |
| Inheritance | `Student`, `Faculty` and `Administrator` inherit from `User` |
| Polymorphism | `polymorphic_dashboard()` calls `display_dashboard()` on different user objects |
| Method overriding | Each child class overrides `get_role()` and `display_dashboard()` |
| Composition / collaboration | Course and academic managers work with user objects and IDs |

## Data files

The JSON files are created and updated automatically:

- `users.json` — account details and password hashes
- `courses.json` — course information and enrollments
- `academic_records.json` — attendance, assignments, submissions, grades and announcements

Do not manually edit these files while the application is running. For a fresh demonstration, close the program and reset the JSON files to their initial empty contents.

## Notes

This is an educational project, not a production-ready college platform. It uses local JSON files and a terminal interface. A production deployment would need a database, stronger authentication controls, authorization auditing, backups and a web interface.
