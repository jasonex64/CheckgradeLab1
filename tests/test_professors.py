import os
import tempfile
import unittest

from checkmygrade.professor import Professor
from checkmygrade.professor_manager import ProfessorManager


class TestProfessorManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.professors_file = os.path.join(self.temp_dir.name, "professors.csv")
        self.manager = ProfessorManager(self.professors_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_professor(self):
        professor = Professor("P1001", "Michael John", "michael@mycsu.edu", "Senior Professor", "DATA200")
        self.manager.add_new_professor(professor)

        self.assertEqual(len(self.manager.professors), 1)
        self.assertEqual(self.manager.professors[0].name, "Michael John")

    def test_modify_professor(self):
        professor = Professor("P1002", "Priya Singh", "priya@mycsu.edu", "Assistant Professor", "DATA201")
        self.manager.add_new_professor(professor)

        self.manager.modify_professor_details(
            "P1002",
            rank="Associate Professor",
            course_id="DATA202",
        )

        updated_professor = self.manager.get_professor("P1002")
        self.assertEqual(updated_professor.rank, "Associate Professor")
        self.assertEqual(updated_professor.course_id, "DATA202")

    def test_delete_professor(self):
        professor = Professor("P1003", "Jordan Lee", "jordan@mycsu.edu", "Lecturer", "DATA203")
        self.manager.add_new_professor(professor)

        deleted = self.manager.delete_professor("P1003")

        self.assertTrue(deleted)
        self.assertEqual(len(self.manager.professors), 0)


if __name__ == "__main__":
    unittest.main()
