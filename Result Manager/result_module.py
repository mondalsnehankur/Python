
# Custom module for Student Result Management System

def calculate_total(m1, m2, m3):
    return m1 + m2 + m3


def calculate_percentage(total, maximum):
    return round((total / maximum) * 100, 2)


def calculate_grade(percentage):
    def grade():
        if percentage >= 80:
            return "A"
        elif percentage >= 60:
            return "B"
        elif percentage >= 40:
            return "C"
        else:
            return "F"

    return grade()


# Lambda function to check pass or fail
check_result = lambda percentage: "Pass" if percentage >= 40 else "Fail"
