import numpy as np

print("=== NumPy Basics ===")

# Array Creation
print("\n1. Array Creation:")
arr1 = np.array([1, 2, 3, 4, 5])
print(f"1D Array: {arr1}")

arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(f"2D Array:\n{arr2}")

zeros = np.zeros((3, 3))
print(f"Zeros array:\n{zeros}")

ones = np.ones((2, 4))
print(f"Ones array:\n{ones}")

arange_arr = np.arange(0, 10, 2)
print(f"Arange (0 to 10, step 2): {arange_arr}")

linspace_arr = np.linspace(0, 1, 5)
print(f"Linspace (0 to 1, 5 points): {linspace_arr}")

# Array Operations
print("\n2. Array Operations:")
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

print(f"Array a: {a}")
print(f"Array b: {b}")
print(f"Addition: {a + b}")
print(f"Subtraction: {b - a}")
print(f"Multiplication: {a * b}")
print(f"Division: {b / a}")
print(f"Power: {a ** 2}")

# Statistical Operations
print("\n3. Statistical Operations:")
data = np.array([10, 20, 30, 40, 50])
print(f"Data: {data}")
print(f"Mean: {np.mean(data)}")
print(f"Median: {np.median(data)}")
print(f"Standard Deviation: {np.std(data)}")
print(f"Sum: {np.sum(data)}")
print(f"Min: {np.min(data)}")
print(f"Max: {np.max(data)}")

# Array Indexing and Slicing
print("\n4. Indexing and Slicing:")
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(f"Original array: {arr}")
print(f"Element at index 3: {arr[3]}")
print(f"First 5 elements: {arr[:5]}")
print(f"Last 3 elements: {arr[-3:]}")
print(f"Every 2nd element: {arr[::2]}")

# Reshaping
print("\n5. Reshaping:")
original = np.arange(12)
print(f"Original (1D): {original}")
reshaped = original.reshape(3, 4)
print(f"Reshaped (3x4):\n{reshaped}")

# Matrix Operations
print("\n6. Matrix Operations:")
matrix_a = np.array([[1, 2], [3, 4]])
matrix_b = np.array([[5, 6], [7, 8]])
print(f"Matrix A:\n{matrix_a}")
print(f"Matrix B:\n{matrix_b}")
print(f"Matrix Multiplication:\n{np.dot(matrix_a, matrix_b)}")
print(f"Transpose of A:\n{matrix_a.T}")

# Random Numbers
print("\n7. Random Numbers:")
np.random.seed(42)
random_array = np.random.rand(5)
print(f"Random array (0-1): {random_array}")
random_int = np.random.randint(1, 100, 5)
print(f"Random integers (1-100): {random_int}")
random_normal = np.random.randn(5)
print(f"Random normal distribution: {random_normal}")

print("\n=== NumPy Basics Complete ===")
