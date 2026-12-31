
# Find Largest and Smallest Elements in a List

numbers = [25, 10, 45, 5, 60, 30]

largest = numbers[0]
smallest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Numbers:", numbers)
print("Largest element:", largest)
print("Smallest element:", smallest)
