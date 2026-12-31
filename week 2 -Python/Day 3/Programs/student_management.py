
students = []


# Function to add student
def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    student = {
        "name": name,
        "roll_no": roll_no
    }

    students.append(student)
    print("Student added successfully!")


# Function to display students
def display_students():
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent Name:", student["name"])
        print("Roll Number:", student["roll_no"])


# Main menu
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
