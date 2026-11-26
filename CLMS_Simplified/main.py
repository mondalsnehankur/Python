from user import User
from student import Student
from faculty import Faculty
from administrator import Administrator
from course import CourseManager
from academic import AcademicManager
from utilities import load_data, save_data, ask_text, ask_number, pause


def make_user(row):
    common = (row["id"], row["name"], row["email"], row["password"])
    if row["role"] == "Student":
        return Student(*common, row.get("program", "General"), row.get("courses", []))
    if row["role"] == "Faculty":
        return Faculty(*common, row.get("department", "General"), row.get("courses", []))
    if row["role"] == "Administrator":
        return Administrator(*common)
    return None


def save_users(users):
    save_data("users.json", [u.to_dict() for u in users.values()])


def load_users():
    users = {}
    for row in load_data("users.json", []):
        user = make_user(row)
        if user:
            users[user.user_id] = user
    return users


def next_id(users, prefix):
    nums = [int(uid[len(prefix):]) for uid in users
            if uid.startswith(prefix) and uid[len(prefix):].isdigit()]
    return f"{prefix}{max(nums, default=0) + 1:03d}"


def polymorphic_dashboard(user):
    """The same function calls the overridden method for every user type."""
    user.dashboard()


def announcements(academic):
    if not academic.data["announcements"]:
        print("No announcements.")
    for item in academic.data["announcements"]:
        print("-", item)


def admin_menu(user, users, courses, academic):
    while True:
        polymorphic_dashboard(user)
        print("\n1 Create student  2 Create faculty  3 View users")
        print("4 View courses    5 Announcement    0 Logout")
        choice = input("Choice: ")
        if choice in ("1", "2"):
            name, email = ask_text("Name: "), ask_text("Email: ").lower()
            if any(u.email == email for u in users.values()):
                print("Email already registered.")
                continue
            password = User.hash_password(ask_text("Password: "))
            if choice == "1":
                uid = next_id(users, "STU")
                obj = Student(uid, name, email, password, ask_text("Program: "))
            else:
                uid = next_id(users, "FAC")
                obj = Faculty(uid, name, email, password, ask_text("Department: "))
            users[uid] = obj
            save_users(users)
            print("Account created:", uid)
        elif choice == "3":
            for u in users.values():
                print(u.user_id, u._name, u.email, u.get_role())
        elif choice == "4":
            courses.show_courses()
        elif choice == "5":
            academic.announce(ask_text("Announcement: "))
            print("Announcement published.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def faculty_menu(user, courses, academic):
    while True:
        polymorphic_dashboard(user)
        print("\n1 Create course  2 View courses  3 Mark attendance")
        print("4 Add assignment 5 Grade student  6 Announcements 0 Logout")
        choice = input("Choice: ")
        if choice == "1":
            cid = courses.add_course(ask_text("Course title: "), user.user_id)
            user.courses.append(cid)
            print("Course created:", cid)
        elif choice == "2":
            courses.show_courses()
        elif choice == "3":
            cid = ask_text("Course ID: ").upper()
            course = courses.find(cid)
            if course and cid in user.courses:
                for sid in course["students"]:
                    status = input(f"{sid} present? (y/n): ").lower()
                    academic.mark_attendance(cid, sid,
                        "Present" if status == "y" else "Absent")
                print("Attendance saved.")
            else:
                print("Course not assigned to you.")
        elif choice == "4":
            cid = ask_text("Course ID: ").upper()
            if cid in user.courses:
                print("Assignment ID:", academic.add_assignment(
                    cid, ask_text("Assignment title: ")))
            else:
                print("Course not assigned to you.")
        elif choice == "5":
            aid, sid = ask_text("Assignment ID: ").upper(), ask_text("Student ID: ").upper()
            academic.grade(aid, sid, ask_number("Marks: "))
            print("Grade saved.")
        elif choice == "6":
            announcements(academic)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def student_menu(user, courses, academic):
    while True:
        polymorphic_dashboard(user)
        print("\n1 View courses  2 Enroll  3 Attendance  4 Assignments")
        print("5 Submit work  6 Grades  7 Announcements  0 Logout")
        choice = input("Choice: ")
        if choice == "1":
            courses.show_courses()
        elif choice == "2":
            courses.show_courses()
            cid = ask_text("Course ID: ").upper()
            ok, message = courses.enroll(cid, user.user_id)
            if ok and cid not in user.courses:
                user.courses.append(cid)
            print(message)
        elif choice == "3":
            for cid in user.courses:
                print(cid, academic.attendance(user.user_id, cid), "%")
        elif choice == "4":
            for a in academic.data["assignments"]:
                if a["course"] in user.courses:
                    print(a["id"], a["course"], a["title"])
        elif choice == "5":
            aid = ask_text("Assignment ID: ").upper()
            if academic.submit(aid, user.user_id, ask_text("Your work: ")):
                print("Submission saved.")
            else:
                print("Assignment not found.")
        elif choice == "6":
            rows = [g for g in academic.data["grades"] if g["student"] == user.user_id]
            for g in rows:
                print(g["assignment"], "Marks:", g["marks"])
            if not rows:
                print("No grades available.")
        elif choice == "7":
            announcements(academic)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
        pause()


def main():
    users = load_users()
    if not any(isinstance(u, Administrator) for u in users.values()):
        users["ADM001"] = Administrator("ADM001", "System Admin", "admin@clms.edu",
                                        User.hash_password("admin123"))
        save_users(users)
    courses, academic = CourseManager(), AcademicManager()

    while True:
        print("\n===== CAMPUS LEARNING MANAGEMENT SYSTEM =====")
        print("1 Login  2 Student registration  3 View courses  4 Polymorphism demo  0 Exit")
        choice = input("Choice: ")
        if choice == "1":
            email, password = ask_text("Email: ").lower(), ask_text("Password: ")
            user = next((u for u in users.values() if u.email == email), None)
            if not user or not user.check_password(password):
                print("Invalid login.")
                continue
            if isinstance(user, Administrator):
                admin_menu(user, users, courses, academic)
            elif isinstance(user, Faculty):
                faculty_menu(user, courses, academic)
                save_users(users)
            elif isinstance(user, Student):
                student_menu(user, courses, academic)
                save_users(users)
        elif choice == "2":
            name, email = ask_text("Name: "), ask_text("Email: ").lower()
            if any(u.email == email for u in users.values()):
                print("Email already registered.")
                continue
            uid = next_id(users, "STU")
            users[uid] = Student(uid, name, email,
                User.hash_password(ask_text("Password: ")), ask_text("Program: "))
            save_users(users)
            print("Registered. Student ID:", uid)
        elif choice == "3":
            courses.show_courses()
            pause()
        elif choice == "4":
            for user in users.values():
                polymorphic_dashboard(user)
            pause()
        elif choice == "0":
            print("Thank you for using CLMS.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
