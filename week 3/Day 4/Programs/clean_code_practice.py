
"""
Student Management System
Demonstrates clean and maintainable Python code.
"""


def calculate_average(marks):
    """Calculate the average of student marks."""
    if not marks:
        return 0

    return sum(marks) / len(marks)


def calculate_grade(average):
    """Return grade based on average marks."""
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


def display_student_report(name, marks):
    """Display a student's academic report."""
    average = calculate_average(marks)
    grade = calculate_grade(average)

    print("\nStudent Report")
    print("--------------------")
    print("Name:", name)
    print("Marks:", marks)
    print("Average:", round(average, 2))
    print("Grade:", grade)


# Main program
def main():
    student_name = "Sneha"
    student_marks = [85, 90, 78, 88, 92]

    display_student_report(student_name, student_marks)


if __name__ == "__main__":
    main()
