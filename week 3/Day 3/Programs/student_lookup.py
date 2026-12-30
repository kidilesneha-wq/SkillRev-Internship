# Student Lookup System using Dictionary

students = {
    101: "Sneha",
    102: "Rahul",
    103: "Priya",
    104: "Amit"
}

print("--- Student Lookup System ---")

roll_number = int(input("Enter student roll number: "))

if roll_number in students:
    print("Student Name:", students[roll_number])
else:
    print("Student not found.")

print("\nAll Student Records:")

for roll, name in students.items():
    print("Roll Number:", roll, "| Name:", name)