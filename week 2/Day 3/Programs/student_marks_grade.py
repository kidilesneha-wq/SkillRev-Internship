def calculate_total(marks):
    return sum(marks)


def calculate_average(total, count):
    return total / count


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Get student details
name = input("Enter student name: ")

marks = []

for i in range(1, 4):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

total = calculate_total(marks)
average = calculate_average(total, len(marks))
grade = calculate_grade(average)

print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", round(average, 2))
print("Grade:", grade)