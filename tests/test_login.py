import csv
import os
import tempfile
import unittest

from checkmygrade.login_manager import LoginManager


class TestLoginManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.login_file = os.path.join(self.temp_dir.name, "login.csv")
        self.manager = LoginManager(self.login_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_register_and_login(self):
        self.manager.register_user("P1001", "Welcome12#_", "professor")

        self.assertTrue(self.manager.login("P1001", "Welcome12#_"))
        self.assertFalse(self.manager.login("P1001", "WrongPassword"))

    def test_password_is_encrypted_in_csv(self):
        self.manager.register_user("S1001", "MyPassword1!", "student")

        with open(self.login_file, "r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            rows = list(reader)

        self.assertNotEqual(rows[0]["password"], "MyPassword1!")
        self.assertTrue(len(rows[0]["password"]) > 0)

    def test_change_password(self):
        self.manager.register_user("S1002", "OldPass123", "student")
        changed = self.manager.change_password("S1002", "OldPass123", "NewPass456")

        self.assertTrue(changed)
        self.assertTrue(self.manager.login("S1002", "NewPass456"))


if __name__ == "__main__":
    unittest.main()
