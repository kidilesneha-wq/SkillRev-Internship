# 1. LIST
print("--- LIST ---")

fruits = ["Apple", "Banana", "Mango"]
fruits.append("Orange")

print("Fruits:", fruits)
print("First Fruit:", fruits[0])


# 2. TUPLE
print("\n--- TUPLE ---")

colors = ("Red", "Green", "Blue")

print("Colors:", colors)
print("First Color:", colors[0])


# 3. SET
print("\n--- SET ---")

numbers = {10, 20, 30, 20, 40}

numbers.add(50)

print("Numbers:", numbers)


# 4. DICTIONARY
print("\n--- DICTIONARY ---")

student = {
    "name": "Sneha",
    "roll_no": 101,
    "course": "Python"
}

student["marks"] = 90

print("Student Details:", student)
print("Student Name:", student["name"])
print("Student Marks:", student["marks"])