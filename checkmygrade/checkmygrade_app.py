import os

from .course_manager import CourseManager
from .login_manager import LoginManager
from .professor_manager import ProfessorManager
from .report_service import ReportService
from .student_manager import StudentManager


class CheckMyGradeApp:
    def __init__(self, data_folder="data"):
        os.makedirs(data_folder, exist_ok=True)

        self.student_manager = StudentManager(os.path.join(data_folder, "students.csv"))
        self.course_manager = CourseManager(os.path.join(data_folder, "courses.csv"))
        self.professor_manager = ProfessorManager(os.path.join(data_folder, "professors.csv"))
        self.login_manager = LoginManager(os.path.join(data_folder, "login.csv"))

        self.report_service = ReportService(
            self.student_manager,
            self.course_manager,
            self.professor_manager,
        )

    def generate_report_by_course(self, course_id):
        return self.report_service.generate_report_by_course(course_id)

    def generate_report_by_professor(self, professor_id):
        return self.report_service.generate_report_by_professor(professor_id)

    def generate_report_by_student(self, student_id):
        return self.report_service.generate_report_by_student(student_id)
