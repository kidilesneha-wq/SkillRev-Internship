
# 1. Bubble Sort
def bubble_sort(arr):
    arr = arr.copy()

    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# 2. Selection Sort
def selection_sort(arr):
    arr = arr.copy()

    for i in range(len(arr)):
        min_index = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# 3. Insertion Sort
def insertion_sort(arr):
    arr = arr.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Test all sorting algorithms
numbers = [64, 25, 12, 22, 11, 90, 34]

print("Original List:", numbers)
print("Bubble Sort:", bubble_sort(numbers))
print("Selection Sort:", selection_sort(numbers))
print("Insertion Sort:", insertion_sort(numbers))
