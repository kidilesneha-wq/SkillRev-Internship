
# Searching Algorithms Comparison

def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1


def binary_search(numbers, target):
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


# Main Program
numbers = [10, 20, 30, 40, 50, 60, 70]
target = 50

linear_result = linear_search(numbers, target)
binary_result = binary_search(numbers, target)

print("Numbers:", numbers)
print("Target:", target)

print("\nLinear Search Result:", linear_result)
print("Binary Search Result:", binary_result)

print("\nTime Complexity Comparison:")
print("Linear Search: O(n)")
print("Binary Search: O(log n)")
