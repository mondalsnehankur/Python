"""
student_utils.py
Custom module for Q1(d): helper functions for student activity information.
"""
def count_registered_students(student_activities):
    """
    Count the students who are registered for at least one activity.
    """
    # A student is "registered" if the activity list is not empty.
    return sum(1 for activities in student_activities.values() if activities)

def display_activity_wise_details(student_activities):
    """
    Display, for every activity, the students who have registered for it.

    Parameters:
        student_activities (dict): {student_name: [activity, ...]}
    """
    # Invert the mapping: activity -> list of students
    activity_wise = {}
    for student_name, activities in student_activities.items():
        for activity in activities:
            activity_wise.setdefault(activity, []).append(student_name)

    print("Activity-wise registration details")
    print("-" * 40)
    for activity in sorted(activity_wise):
        students = activity_wise[activity]
        print(f"{activity:<10} ({len(students)} student(s)): {', '.join(students)}")