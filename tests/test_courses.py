import os
import tempfile
import unittest

from checkmygrade.course import Course
from checkmygrade.course_manager import CourseManager


class TestCourseManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.courses_file = os.path.join(self.temp_dir.name, "courses.csv")
        self.manager = CourseManager(self.courses_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_course(self):
        course = Course("DATA200", "Data Science", 3)
        self.manager.add_new_course(course)

        self.assertEqual(len(self.manager.courses), 1)
        self.assertEqual(self.manager.courses[0].course_name, "Data Science")

    def test_update_course(self):
        course = Course("DATA201", "Python Basics", 3)
        self.manager.add_new_course(course)

        self.manager.update_course("DATA201", course_name="Python Programming", credits=4)

        updated_course = self.manager.get_course("DATA201")
        self.assertEqual(updated_course.course_name, "Python Programming")
        self.assertEqual(updated_course.credits, 4)

    def test_delete_course(self):
        course = Course("DATA202", "Statistics", 3)
        self.manager.add_new_course(course)

        deleted = self.manager.delete_course("DATA202")

        self.assertTrue(deleted)
        self.assertEqual(len(self.manager.courses), 0)


if __name__ == "__main__":
    unittest.main()
