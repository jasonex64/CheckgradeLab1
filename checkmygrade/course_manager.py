from .course import Course
from .storage import load_rows, save_rows


class CourseManager:
    FIELDNAMES = ["course_id", "course_name", "credits"]

    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.courses = []
        self.load_from_file()

    def load_from_file(self):
        rows = load_rows(self.csv_file, self.FIELDNAMES)
        self.courses = [Course.from_dict(row) for row in rows]
        return self.courses

    def save_to_file(self):
        rows = [course.to_dict() for course in self.courses]
        save_rows(self.csv_file, self.FIELDNAMES, rows)

    def get_course(self, course_id):
        for course in self.courses:
            if course.course_id == course_id:
                return course
        return None

    def add_new_course(self, course):
        if self.get_course(course.course_id) is not None:
            raise ValueError("Course ID already exists.")

        self.courses.append(course)
        self.save_to_file()

    def delete_course(self, course_id):
        course = self.get_course(course_id)
        if course is None:
            return False

        self.courses.remove(course)
        self.save_to_file()
        return True

    def update_course(self, course_id, **changes):
        course = self.get_course(course_id)
        if course is None:
            raise ValueError("Course not found.")

        course.update_course(**changes)
        self.save_to_file()
        return course

    def display_courses(self):
        return [course.display_course() for course in self.courses]
