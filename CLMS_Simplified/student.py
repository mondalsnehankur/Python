from user import User


class Student(User):
    def __init__(self, user_id, name, email, password_hash,
                 program="General", courses=None):
        super().__init__(user_id, name, email, password_hash)
        self.program = program
        self.courses = courses or []

    def get_role(self):
        return "Student"

    def dashboard(self):
        print(f"\nWelcome, {self._name} (Student)")
        print(f"Program: {self.program} | Courses: {len(self.courses)}")

    def to_dict(self):
        data = self.common_data()
        data.update({"program": self.program, "courses": self.courses})
        return data
