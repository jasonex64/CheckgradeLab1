from .grades import Grades


class Student:
    def __init__(self, student_id, first_name, last_name, email_address, course_id, marks, grade=None):
        if not str(student_id).strip():
            raise ValueError("student_id cannot be empty.")

        self.student_id = str(student_id).strip()
        self.first_name = str(first_name).strip()
        self.last_name = str(last_name).strip()
        self.email_address = str(email_address).strip()
        self.course_id = str(course_id).strip()
        self.marks = Grades.validate_marks(marks)

        calculated_grade = Grades.calculate_grade(self.marks)
        if grade is None or str(grade).strip() == "":
            self.grade = calculated_grade
        else:
            # Keep the stored value consistent with marks.
            self.grade = calculated_grade

    def display_record(self):
        return self.to_dict()

    def update_student_record(
        self,
        first_name=None,
        last_name=None,
        email_address=None,
        course_id=None,
        marks=None,
        grade=None,
    ):
        if first_name is not None:
            self.first_name = str(first_name).strip()

        if last_name is not None:
            self.last_name = str(last_name).strip()

        if email_address is not None:
            self.email_address = str(email_address).strip()

        if course_id is not None:
            self.course_id = str(course_id).strip()

        if marks is not None:
            self.marks = Grades.validate_marks(marks)
            self.grade = Grades.calculate_grade(self.marks)
        elif grade is not None:
            self.grade = str(grade).strip().upper()

    def check_my_grades(self):
        return self.grade

    def check_my_marks(self):
        return self.marks

    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def _format_marks(self):
        if float(self.marks).is_integer():
            return str(int(self.marks))
        return str(self.marks)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email_address": self.email_address,
            "course_id": self.course_id,
            "grade": self.grade,
            "marks": self._format_marks(),
        }

    @classmethod
    def from_dict(cls, row):
        return cls(
            student_id=row["student_id"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            email_address=row["email_address"],
            course_id=row["course_id"],
            grade=row.get("grade"),
            marks=row["marks"],
        )
