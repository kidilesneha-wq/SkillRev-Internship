# Big O Notation – DSA Notes

## 1. Introduction

Big O Notation is used to describe how an algorithm's running time or memory usage grows as the input size increases.

It helps us understand the efficiency of an algorithm.

## 2. Types of Big O Notation

### O(1) – Constant Time
The execution time remains constant regardless of input size.

**Example:**
```python
numbers = [10, 20, 30, 40, 50]
print(numbers[0])
```

### O(n) – Linear Time
The execution time increases with the input size.

**Example:**
```python
numbers = [10, 20, 30, 40, 50]

for number in numbers:
    print(number)
```

### O(log n) – Logarithmic Time
The input size is reduced by half in each step.

**Example:** Binary Search in a sorted list.

```python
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
```

### O(n²) – Quadratic Time
The execution time increases approximately with the square of the input size.

**Example:**
```python
numbers = [1, 2, 3, 4]

for i in numbers:
    for j in numbers:
        print(i, j)
```

## 3. Time Complexity vs Space Complexity

**Time Complexity:** Measures how the execution time grows with input size.

**Space Complexity:** Measures how the additional memory usage grows with input size.

## 4. Comparison

| Big O | Name | Example |
|---|---|---|
| O(1) | Constant | Array element access |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Single loop |
| O(n²) | Quadratic | Nested loops |

## 5. Conclusion

Big O Notation helps developers understand algorithm efficiency and choose better solutions.

Learning time and space complexity is an important foundation for Data Structures and Algorithms (DSA).