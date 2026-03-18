from .professor import Professor
from .storage import load_rows, save_rows


class ProfessorManager:
    FIELDNAMES = ["professor_id", "name", "email_address", "rank", "course_id"]

    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.professors = []
        self.load_from_file()

    def load_from_file(self):
        rows = load_rows(self.csv_file, self.FIELDNAMES)
        self.professors = [Professor.from_dict(row) for row in rows]
        return self.professors

    def save_to_file(self):
        rows = [professor.to_dict() for professor in self.professors]
        save_rows(self.csv_file, self.FIELDNAMES, rows)

    def get_professor(self, professor_id):
        for professor in self.professors:
            if professor.professor_id == professor_id:
                return professor
        return None

    def add_new_professor(self, professor):
        if self.get_professor(professor.professor_id) is not None:
            raise ValueError("Professor ID already exists.")

        self.professors.append(professor)
        self.save_to_file()

    def delete_professor(self, professor_id):
        professor = self.get_professor(professor_id)
        if professor is None:
            return False

        self.professors.remove(professor)
        self.save_to_file()
        return True

    def modify_professor_details(self, professor_id, **changes):
        professor = self.get_professor(professor_id)
        if professor is None:
            raise ValueError("Professor not found.")

        professor.modify_professor_details(**changes)
        self.save_to_file()
        return professor

    def professor_details(self):
        return [professor.professor_details() for professor in self.professors]

    def get_professors_by_course(self, course_id):
        return [professor for professor in self.professors if professor.course_id == course_id]
