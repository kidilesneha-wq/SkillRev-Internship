
# Big O Notation - Practical Examples

# 1. O(1) - Constant Time
def constant_time(numbers):
    print("First element:", numbers[0])


# 2. O(n) - Linear Time
def linear_time(numbers):
    for number in numbers:
        print(number)


# 3. O(log n) - Logarithmic Time
def logarithmic_time(numbers, target):
    low = 0
    high = len(numbers) - 1

    while low <= high:
        mid = (low + high) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# 4. O(n^2) - Quadratic Time
def quadratic_time(numbers):
    for i in numbers:
        for j in numbers:
            print(i, j)


# Main Program
numbers = [10, 20, 30, 40, 50]

print("O(1) - Constant Time")
constant_time(numbers)

print("\nO(n) - Linear Time")
linear_time(numbers)

print("\nO(log n) - Logarithmic Time")
print("Target position:", logarithmic_time(numbers, 30))

print("\nO(n^2) - Quadratic Time")
quadratic_time(numbers)

print("\nBig O Practice Completed Successfully!")
