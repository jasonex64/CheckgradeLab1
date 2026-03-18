import os
import tempfile
import unittest

from checkmygrade.student import Student
from checkmygrade.student_manager import StudentManager


class TestStudentManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.students_file = os.path.join(self.temp_dir.name, "students.csv")
        self.manager = StudentManager(self.students_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_student(self):
        student = Student("S1001", "Sam", "Carpenter", "sam@mycsu.edu", "DATA200", 96)
        self.manager.add_new_student(student)

        self.assertEqual(len(self.manager.students), 1)
        self.assertEqual(self.manager.students[0].grade, "A")

    def test_update_student(self):
        student = Student("S1002", "Ana", "Lopez", "ana@mycsu.edu", "DATA200", 84)
        self.manager.add_new_student(student)

        self.manager.update_student_record("S1002", marks=91, email_address="ana.lopez@mycsu.edu")

        updated_student = self.manager.get_student("S1002")
        self.assertEqual(updated_student.grade, "A")
        self.assertEqual(updated_student.email_address, "ana.lopez@mycsu.edu")

    def test_delete_student(self):
        student = Student("S1003", "Lee", "Brown", "lee@mycsu.edu", "DATA201", 75)
        self.manager.add_new_student(student)

        deleted = self.manager.delete_student("S1003")

        self.assertTrue(deleted)
        self.assertEqual(len(self.manager.students), 0)

    def test_load_students_from_file(self):
        student = Student("S1004", "Mia", "Chen", "mia@mycsu.edu", "DATA202", 88)
        self.manager.add_new_student(student)

        second_manager = StudentManager(self.students_file)

        self.assertEqual(len(second_manager.students), 1)
        self.assertEqual(second_manager.students[0].student_id, "S1004")


if __name__ == "__main__":
    unittest.main()
