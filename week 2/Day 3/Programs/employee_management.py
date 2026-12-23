employees = []


def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    salary = float(input("Enter Employee Salary: "))

    employee = {
        "id": emp_id,
        "name": name,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully!")


def display_employees():
    if not employees:
        print("No employee records found.")
        return

    for employee in employees:
        print("\nEmployee ID:", employee["id"])
        print("Employee Name:", employee["name"])
        print("Employee Salary:", employee["salary"])


while True:
    print("\n--- Employee Management System ---")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        display_employees()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")