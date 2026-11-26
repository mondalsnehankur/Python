from user import User


class Administrator(User):
    def get_role(self):
        return "Administrator"

    def dashboard(self):
        print(f"\nWelcome, {self._name} (Administrator)")
        print("Manage users, courses and campus announcements.")

    def to_dict(self):
        return self.common_data()
