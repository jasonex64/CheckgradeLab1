import os
import tempfile
import unittest

from checkmygrade.checkmygrade_app import CheckMyGradeApp
from checkmygrade.course import Course
from checkmygrade.professor import Professor
from checkmygrade.student import Student


class TestReportsAndPerformance(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.app = CheckMyGradeApp(self.temp_dir.name)

        self.app.course_manager.add_new_course(Course("DATA200", "Data Science", 3))
        self.app.course_manager.add_new_course(Course("DATA201", "Python Programming", 4))
        self.app.course_manager.add_new_course(Course("DATA202", "Statistics", 3))

        self.app.professor_manager.add_new_professor(
            Professor("P1001", "Michael John", "michael@mycsu.edu", "Senior Professor", "DATA200")
        )
        self.app.professor_manager.add_new_professor(
            Professor("P1002", "Priya Singh", "priya@mycsu.edu", "Associate Professor", "DATA201")
        )
        self.app.professor_manager.add_new_professor(
            Professor("P1003", "Jordan Lee", "jordan@mycsu.edu", "Lecturer", "DATA202")
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def _create_1000_students(self):
        for index in range(1000):
            course_id = ["DATA200", "DATA201", "DATA202"][index % 3]
            marks = 60 + (index % 41)
            student = Student(
                student_id=f"S{1000 + index}",
                first_name=f"First{index}",
                last_name=f"Last{index}",
                email_address=f"student{index}@mycsu.edu",
                course_id=course_id,
                marks=marks,
            )
            self.app.student_manager.add_new_student(student)

    def test_load_search_sort_and_reports(self):
        self._create_1000_students()

        reloaded_app = CheckMyGradeApp(self.temp_dir.name)
        self.assertEqual(len(reloaded_app.student_manager.students), 1000)

        search_results, search_time = reloaded_app.student_manager.search_records(
            "email_address",
            "student500@mycsu.edu",
        )
        print(f"Search time for 1000 records: {search_time:.6f} seconds")

        self.assertEqual(len(search_results), 1)
        self.assertEqual(search_results[0]["student_id"], "S1500")

        sorted_by_marks, marks_sort_time = reloaded_app.student_manager.sort_records(
            "marks",
            descending=False,
        )
        print(f"Sort by marks time: {marks_sort_time:.6f} seconds")

        self.assertLessEqual(float(sorted_by_marks[0]["marks"]), float(sorted_by_marks[-1]["marks"]))

        sorted_by_email_desc, email_sort_time = reloaded_app.student_manager.sort_records(
            "email_address",
            descending=True,
        )
        print(f"Sort by email time: {email_sort_time:.6f} seconds")

        self.assertGreaterEqual(
            sorted_by_email_desc[0]["email_address"],
            sorted_by_email_desc[-1]["email_address"],
        )

        report_by_course = reloaded_app.generate_report_by_course("DATA200")
        self.assertIsNotNone(report_by_course)
        self.assertEqual(report_by_course["course"]["course_id"], "DATA200")
        self.assertTrue(len(report_by_course["students"]) > 0)

        report_by_professor = reloaded_app.generate_report_by_professor("P1001")
        self.assertIsNotNone(report_by_professor)
        self.assertEqual(report_by_professor["professor"]["professor_id"], "P1001")

        report_by_student = reloaded_app.generate_report_by_student("S1500")
        self.assertIsNotNone(report_by_student)
        self.assertEqual(report_by_student["student"]["student_id"], "S1500")

        average_marks = reloaded_app.student_manager.average_marks_for_course("DATA200")
        median_marks = reloaded_app.student_manager.median_marks_for_course("DATA200")

        self.assertTrue(0 <= average_marks <= 100)
        self.assertTrue(0 <= median_marks <= 100)


if __name__ == "__main__":
    unittest.main()
