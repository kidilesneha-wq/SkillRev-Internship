
from pathlib import Path

FILE_PATH = Path(__file__).parent.parent / "Files" / "students.txt"


def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter course name: ")

    with open(FILE_PATH, "a", encoding="utf-8") as file:
        file.write(f"{name}, {age}, {course}\n")

    print("Student record added successfully!")


def view_students():
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            print("\nStudent Records:")
            print(file.read())

    except FileNotFoundError:
        print("Student file not found.")


while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
