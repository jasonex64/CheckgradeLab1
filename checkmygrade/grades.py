class Grades:
    """Utility class for grade calculations."""

    @staticmethod
    def validate_marks(marks):
        value = float(marks)
        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100.")
        return round(value, 2)

    @staticmethod
    def calculate_grade(marks):
        value = Grades.validate_marks(marks)

        if value >= 90:
            return "A"
        if value >= 80:
            return "B"
        if value >= 70:
            return "C"
        if value >= 60:
            return "D"
        return "F"

    @staticmethod
    def marks_range_for_grade(grade):
        grade = str(grade).upper().strip()
        ranges = {
            "A": "90-100",
            "B": "80-89",
            "C": "70-79",
            "D": "60-69",
            "F": "0-59",
        }
        return ranges.get(grade, "Unknown")
