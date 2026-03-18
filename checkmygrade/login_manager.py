from .login_user import LoginUser
from .storage import load_rows, save_rows


class LoginManager:
    FIELDNAMES = ["user_id", "password", "role"]

    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.users = []
        self.load_from_file()

    def load_from_file(self):
        rows = load_rows(self.csv_file, self.FIELDNAMES)
        self.users = [LoginUser.from_dict(row) for row in rows]
        return self.users

    def save_to_file(self):
        rows = [user.to_dict() for user in self.users]
        save_rows(self.csv_file, self.FIELDNAMES, rows)

    def get_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def register_user(self, user_id, password, role):
        if self.get_user(user_id) is not None:
            raise ValueError("User ID already exists.")

        user = LoginUser(user_id, password, role)
        user.encrypt_password()
        self.users.append(user)
        self.save_to_file()
        return user

    def login(self, user_id, password):
        user = self.get_user(user_id)
        if user is None:
            return False

        return user.decrypt_password() == password

    def change_password(self, user_id, old_password, new_password):
        user = self.get_user(user_id)
        if user is None:
            return False

        if user.decrypt_password() != old_password:
            return False

        user.change_password(new_password)
        self.save_to_file()
        return True

    def logout(self, user_id):
        return self.get_user(user_id) is not None
