from abc import ABC, abstractmethod
import hashlib


class User(ABC):
    def __init__(self, user_id, name, email, password_hash):
        self.user_id = user_id
        self._name = name                 # Protected member
        self.__email = email              # Private member
        self.__password_hash = password_hash

    @property
    def email(self):
        return self.__email

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def check_password(self, password):
        return self.__password_hash == self.hash_password(password)

    def display_profile(self):
        print(f"{self.user_id} | {self._name} | {self.__email}")

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def dashboard(self):
        pass

    def common_data(self):
        return {"id": self.user_id, "name": self._name,
                "email": self.__email, "password": self.__password_hash,
                "role": self.get_role()}
