class ReportService:
    def __init__(self, student_manager, course_manager, professor_manager):
        self.student_manager = student_manager
        self.course_manager = course_manager
        self.professor_manager = professor_manager

    def generate_report_by_course(self, course_id):
        course = self.course_manager.get_course(course_id)
        if course is None:
            return None

        students = [
            student.display_record()
            for student in self.student_manager.get_students_by_course(course_id)
        ]
        professors = [
            professor.professor_details()
            for professor in self.professor_manager.get_professors_by_course(course_id)
        ]

        return {
            "course": course.display_course(),
            "students": students,
            "professors": professors,
            "average_marks": self.student_manager.average_marks_for_course(course_id),
            "median_marks": self.student_manager.median_marks_for_course(course_id),
        }

    def generate_report_by_professor(self, professor_id):
        professor = self.professor_manager.get_professor(professor_id)
        if professor is None:
            return None

        course_report = self.generate_report_by_course(professor.course_id)
        return {
            "professor": professor.professor_details(),
            "course_report": course_report,
        }

    def generate_report_by_student(self, student_id):
        student = self.student_manager.get_student(student_id)
        if student is None:
            return None

        course = self.course_manager.get_course(student.course_id)
        professors = [
            professor.professor_details()
            for professor in self.professor_manager.get_professors_by_course(student.course_id)
        ]

        return {
            "student": student.display_record(),
            "course": course.display_course() if course else None,
            "professors": professors,
        }
