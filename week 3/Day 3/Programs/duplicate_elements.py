# Find Duplicate Elements using Sets

numbers = [10, 20, 30, 20, 40, 50, 10, 60, 30]

unique = set()
duplicates = set()

for number in numbers:
    if number in unique:
        duplicates.add(number)
    else:
        unique.add(number)

print("Original List:", numbers)
print("Unique Elements:", unique)
print("Duplicate Elements:", duplicates)