class Professor:
    def __init__(self, professor_id, name, email_address, rank, course_id):
        if not str(professor_id).strip():
            raise ValueError("professor_id cannot be empty.")

        self.professor_id = str(professor_id).strip()
        self.name = str(name).strip()
        self.email_address = str(email_address).strip()
        self.rank = str(rank).strip()
        self.course_id = str(course_id).strip()

    def professor_details(self):
        return self.to_dict()

    def modify_professor_details(self, name=None, email_address=None, rank=None, course_id=None):
        if name is not None:
            self.name = str(name).strip()

        if email_address is not None:
            self.email_address = str(email_address).strip()

        if rank is not None:
            self.rank = str(rank).strip()

        if course_id is not None:
            self.course_id = str(course_id).strip()

    def show_course_details_by_professor(self):
        return self.course_id

    def to_dict(self):
        return {
            "professor_id": self.professor_id,
            "name": self.name,
            "email_address": self.email_address,
            "rank": self.rank,
            "course_id": self.course_id,
        }

    @classmethod
    def from_dict(cls, row):
        return cls(
            professor_id=row["professor_id"],
            name=row["name"],
            email_address=row["email_address"],
            rank=row["rank"],
            course_id=row["course_id"],
        )
