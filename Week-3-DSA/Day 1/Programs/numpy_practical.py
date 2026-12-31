
import numpy as np

# 1. Creating NumPy arrays
arr = np.array([10, 20, 30, 40, 50])
print("Original Array:", arr)

# 2. Array dimensions
print("Dimensions:", arr.ndim)

# 3. Array shape
print("Shape:", arr.shape)

# 4. Array size
print("Size:", arr.size)

# 5. Array data type
print("Data Type:", arr.dtype)

# 6. Creating a 2D array
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:")
print(arr2)

# 7. Mathematical operations
print("\nAddition:", arr + 5)
print("Subtraction:", arr - 5)
print("Multiplication:", arr * 2)
print("Division:", arr / 2)

# 8. Array calculations
print("\nSum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# 9. Reshaping an array
new_arr = np.arange(1, 10).reshape(3, 3)
print("\nReshaped Array:")
print(new_arr)

# 10. Accessing array elements
print("\nFirst Element:", arr[0])
print("Last Element:", arr[-1])

# 11. Array slicing
print("Sliced Array:", arr[1:4])

# 12. Sorting an array
numbers = np.array([50, 10, 40, 20, 30])
print("\nSorted Array:", np.sort(numbers))

# 13. Creating zeros and ones
print("\nZeros Array:", np.zeros(5))
print("Ones Array:", np.ones(5))

print("\nNumPy Practice Completed Successfully!")
