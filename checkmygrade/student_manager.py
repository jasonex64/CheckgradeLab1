import time
from statistics import median

from .storage import load_rows, save_rows
from .student import Student


class StudentManager:
    FIELDNAMES = [
        "student_id",
        "first_name",
        "last_name",
        "email_address",
        "course_id",
        "grade",
        "marks",
    ]

    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.students = []
        self.load_from_file()

    def load_from_file(self):
        rows = load_rows(self.csv_file, self.FIELDNAMES)
        self.students = [Student.from_dict(row) for row in rows]
        return self.students

    def save_to_file(self):
        rows = [student.to_dict() for student in self.students]
        save_rows(self.csv_file, self.FIELDNAMES, rows)

    def get_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def add_new_student(self, student):
        if self.get_student(student.student_id) is not None:
            raise ValueError("Student ID already exists.")

        self.students.append(student)
        self.save_to_file()

    def delete_student(self, student_id):
        student = self.get_student(student_id)
        if student is None:
            return False

        self.students.remove(student)
        self.save_to_file()
        return True

    def update_student_record(self, student_id, **changes):
        student = self.get_student(student_id)
        if student is None:
            raise ValueError("Student not found.")

        student.update_student_record(**changes)
        self.save_to_file()
        return student

    def display_records(self):
        return [student.display_record() for student in self.students]

    def search_records(self, field, value):
        if not self.students:
            return [], 0.0

        if not hasattr(self.students[0], field):
            raise ValueError("Invalid search field.")

        start_time = time.perf_counter()
        search_value = str(value).strip().lower()
        results = []

        for student in self.students:
            current_value = str(getattr(student, field, "")).lower()
            if search_value in current_value:
                results.append(student.display_record())

        total_time = time.perf_counter() - start_time
        return results, total_time

    def sort_records(self, field, descending=False):
        if not self.students:
            return [], 0.0

        if not hasattr(self.students[0], field):
            raise ValueError("Invalid sort field.")

        start_time = time.perf_counter()
        sorted_students = sorted(
            self.students,
            key=lambda student: getattr(student, field),
            reverse=descending,
        )
        total_time = time.perf_counter() - start_time

        return [student.display_record() for student in sorted_students], total_time

    def check_my_grades(self, student_id):
        student = self.get_student(student_id)
        if student is None:
            return None
        return student.check_my_grades()

    def check_my_marks(self, student_id):
        student = self.get_student(student_id)
        if student is None:
            return None
        return student.check_my_marks()

    def average_marks_for_course(self, course_id):
        marks = [student.marks for student in self.students if student.course_id == course_id]
        if not marks:
            return 0.0
        return round(sum(marks) / len(marks), 2)

    def median_marks_for_course(self, course_id):
        marks = [student.marks for student in self.students if student.course_id == course_id]
        if not marks:
            return 0.0
        return round(float(median(marks)), 2)

    def get_students_by_course(self, course_id):
        return [student for student in self.students if student.course_id == course_id]
