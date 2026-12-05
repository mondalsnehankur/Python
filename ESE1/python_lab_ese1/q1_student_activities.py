# (d) Import the custom module (must be in the same folder)
import student_utils


def read_activities(activities_offered):
    """Read comma-separated activities from the user; keep only valid ones."""
    entered = input(f"Enter activities ({', '.join(activities_offered)}) separated by commas: ")
    lookup = {activity.lower(): activity for activity in activities_offered}
    chosen = []
    for item in entered.split(","):
        key = item.strip().lower()
        if key in lookup:
            if lookup[key] not in chosen:
                chosen.append(lookup[key])
        elif key:
            print(f"  '{item.strip()}' is not an offered activity - ignored.")
    return chosen


def find_student(student_activities, name):
    """Return the stored key matching name (case-insensitive), else None."""
    for stored_name in student_activities:
        if stored_name.lower() == name.strip().lower():
            return stored_name
    return None


def part_a_list_and_tuple():
    """(a) List of students, tuple of activities. Returns both for later parts."""
    print("=" * 60)
    print("Q1(a): List and Tuple")
    print("=" * 60)

    # List of at least five student names (mutable)
    student_names = ["Aditya", "Akash", "Alan", "Ananya", "Anjul", "Ansh", "Ansh R", "Aryan"]
    # Tuple of activities offered (immutable)
    activities_offered = ("SWO-CMS", "SWO-Natya", "CAI", "SWO-Hospitality", "CISF")

    print("Students (initial)   :", student_names)

    # Adding a student to the list (input from the user)
    new_student = input("Enter a student name to add to the list: ").strip()
    if not new_student:
        print("No name entered.")
    elif new_student.lower() in (name.lower() for name in student_names):
        print(f"{new_student} is already in the list.")
    else:
        student_names.append(new_student)
    print("Students after add   :", student_names)

    # Accessing tuple elements
    print("Activities offered   :", activities_offered)
    print("First activity       :", activities_offered[0])
    print("Last activity        :", activities_offered[-1])
    print("Activities [1:3]     :", activities_offered[1:3])
    for index, activity in enumerate(activities_offered, start=1):
        print(f"  {index}. {activity}")
    print()
    return student_names, activities_offered


def part_b_sets():
    """(b) Two sets for Activity A and Activity B."""
    print("=" * 60)
    print("Q1(b): Sets")
    print("=" * 60)

    activity_a_students = {"Aditya", "Akash", "Alan", "Ananya"}   # SWO-CMS
    activity_b_students = {"Akash", "Ananya", "Anjul", "Ansh"}    # SWO-Natya

    print("Activity A (SWO-CMS) students   :", sorted(activity_a_students))
    print("Activity B (SWO-Natya) students :", sorted(activity_b_students))
    print("Intersection (both) :", sorted(activity_a_students & activity_b_students))
    print("Union (either)      :", sorted(activity_a_students | activity_b_students))
    print()


def part_c_dictionary(activities_offered):
    """(c) Dictionary: student name -> selected activities. Returns it for (d)."""
    print("=" * 60)
    print("Q1(c): Dictionary")
    print("=" * 60)

    student_activities = {
        "Aditya": ["SWO-CMS", "CAI"],
        "Akash": ["SWO-CMS", "SWO-Natya"],
        "Alan": ["SWO-CMS"],
        "Ananya": ["SWO-CMS", "SWO-Natya"],
        "Anjul": ["SWO-Natya", "CISF"],
        "Ansh": ["SWO-Natya", "SWO-Hospitality"],
        "Ansh R": ["CAI"],
        "Aryan": ["CISF"],
    }
    print("Initial dictionary:", student_activities)

    # Adding an entry (input from the user)
    name = input("\nEnter a student name to ADD to the dictionary: ").strip()
    if not name:
        print("No name entered.")
    elif find_student(student_activities, name):
        print(f"{name} already exists. Use the update step instead.")
    else:
        student_activities[name] = read_activities(activities_offered)
        print(f"Added {name}:", student_activities[name])

    # Updating an entry - add one more activity (input from the user)
    name = find_student(student_activities, input("\nEnter a student name to ADD an activity to: "))
    if name:
        for activity in read_activities(activities_offered):
            if activity not in student_activities[name]:
                student_activities[name].append(activity)
        print(f"Updated {name}:", student_activities[name])
    else:
        print("Student not found.")

    # Updating an entry - replace the whole entry (input from the user)
    name = find_student(student_activities, input("\nEnter a student name to REPLACE the activities of: "))
    if name:
        student_activities[name] = read_activities(activities_offered)
        print(f"Replaced {name}:", student_activities[name])
    else:
        print("Student not found.")

    # Retrieving an entry (input from the user)
    entered = input("\nEnter a student name to RETRIEVE: ")
    name = find_student(student_activities, entered)
    print(f"Retrieved {name}:" if name else f"Retrieved {entered.strip()!r}:",
          student_activities[name] if name else "Not registered")
    print()
    return student_activities


def part_d_module(student_activities, activities_offered):
    """(d) Call both functions of the custom module."""
    print("=" * 60)
    print("Q1(d): Custom module 'student_utils'")
    print("=" * 60)

    total = student_utils.count_registered_students(student_activities)
    print("Total registered students:", total)
    print()
    student_utils.display_activity_wise_details(student_activities, activities_offered)
    print()


def main():
    student_names, activities_offered = part_a_list_and_tuple()
    part_b_sets()
    student_activities = part_c_dictionary(activities_offered)
    part_d_module(student_activities, activities_offered)


if __name__ == "__main__":
    main()