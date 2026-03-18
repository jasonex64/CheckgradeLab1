class Course:
    def __init__(self, course_id, course_name, credits):
        if not str(course_id).strip():
            raise ValueError("course_id cannot be empty.")

        self.course_id = str(course_id).strip()
        self.course_name = str(course_name).strip()
        self.credits = int(credits)

    def display_course(self):
        return self.to_dict()

    def update_course(self, course_name=None, credits=None):
        if course_name is not None:
            self.course_name = str(course_name).strip()

        if credits is not None:
            self.credits = int(credits)

    def to_dict(self):
        return {
            "course_id": self.course_id,
            "course_name": self.course_name,
            "credits": str(self.credits),
        }

    @classmethod
    def from_dict(cls, row):
        return cls(
            course_id=row["course_id"],
            course_name=row["course_name"],
            credits=row["credits"],
        )
