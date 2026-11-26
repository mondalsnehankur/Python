from utilities import load_data, save_data


class CourseManager:
    def __init__(self):
        self.courses = load_data("courses.json", [])

    def save(self):
        save_data("courses.json", self.courses)

    def find(self, course_id):
        return next((c for c in self.courses if c["id"] == course_id.upper()), None)

    def add_course(self, title, faculty_id):
        course_id = f"CRS{len(self.courses) + 1:03d}"
        self.courses.append({"id": course_id, "title": title,
                             "faculty": faculty_id, "students": []})
        self.save()
        return course_id

    def enroll(self, course_id, student_id):
        course = self.find(course_id)
        if not course:
            return False, "Course not found."
        if student_id in course["students"]:
            return False, "Already enrolled."
        course["students"].append(student_id)
        self.save()
        return True, "Enrollment successful."

    def show_courses(self):
        if not self.courses:
            print("No courses available.")
        for c in self.courses:
            print(f"{c['id']} - {c['title']} | Faculty: {c['faculty']} "
                  f"| Students: {len(c['students'])}")
