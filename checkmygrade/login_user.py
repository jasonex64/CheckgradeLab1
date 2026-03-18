from .encryption import SimpleCipher


class LoginUser:
    def __init__(self, user_id, password, role):
        if not str(user_id).strip():
            raise ValueError("user_id cannot be empty.")

        self.user_id = str(user_id).strip()
        self.password = str(password).strip()
        self.role = str(role).strip()

    def encrypt_password(self):
        self.password = SimpleCipher.encrypt(self.password)
        return self.password

    def decrypt_password(self):
        return SimpleCipher.decrypt(self.password)

    def change_password(self, new_password):
        self.password = str(new_password).strip()
        self.encrypt_password()

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "password": self.password,
            "role": self.role,
        }

    @classmethod
    def from_dict(cls, row):
        return cls(
            user_id=row["user_id"],
            password=row["password"],
            role=row["role"],
        )
