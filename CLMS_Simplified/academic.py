from utilities import load_data, save_data


class AcademicManager:
    def __init__(self):
        self.data = load_data("academic.json", {
            "attendance": [], "assignments": [], "submissions": [],
            "grades": [], "announcements": []})

    def save(self):
        save_data("academic.json", self.data)

    def mark_attendance(self, course_id, student_id, status):
        self.data["attendance"].append({"course": course_id,
                                        "student": student_id, "status": status})
        self.save()

    def attendance(self, student_id, course_id):
        records = [r for r in self.data["attendance"]
                   if r["student"] == student_id and r["course"] == course_id]
        if not records:
            return 0
        present = sum(r["status"] == "Present" for r in records)
        return round(present / len(records) * 100, 1)

    def add_assignment(self, course_id, title):
        aid = f"AS{len(self.data['assignments']) + 1:03d}"
        self.data["assignments"].append({"id": aid, "course": course_id,
                                         "title": title})
        self.save()
        return aid

    def submit(self, assignment_id, student_id, answer):
        assignment = next((a for a in self.data["assignments"]
                           if a["id"] == assignment_id), None)
        if not assignment:
            return False
        self.data["submissions"].append({"assignment": assignment_id,
                                         "student": student_id, "answer": answer})
        self.save()
        return True

    def grade(self, assignment_id, student_id, marks):
        self.data["grades"].append({"assignment": assignment_id,
                                    "student": student_id, "marks": marks})
        self.save()

    def announce(self, message):
        self.data["announcements"].append(message)
        self.save()
