from user import User


class Faculty(User):
    def __init__(self, user_id, name, email, password_hash,
                 department="General", courses=None):
        super().__init__(user_id, name, email, password_hash)
        self.department = department
        self.courses = courses or []

    def get_role(self):
        return "Faculty"

    def dashboard(self):
        print(f"\nWelcome, {self._name} (Faculty)")
        print(f"Department: {self.department} | Courses: {len(self.courses)}")

    def to_dict(self):
        data = self.common_data()
        data.update({"department": self.department, "courses": self.courses})
        return data
