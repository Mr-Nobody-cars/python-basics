# Python Functions Demonstration

print("=== Python Functions Demo ===")

# 1. Basic Function
def greet(name):
    """Simple greeting function"""
    return f"Hello, {name}!"

print("\n1. Basic Function:")
print(greet("Parth"))

# 2. Function with Multiple Parameters
def add_numbers(a, b):
    """Add two numbers and return the result"""
    return a + b

print("\n2. Multiple Parameters:")
result = add_numbers(10, 20)
print(f"10 + 20 = {result}")

# 3. Function with Default Parameters
def power(base, exponent=2):
    """Calculate power with default exponent of 2"""
    return base ** exponent

print("\n3. Default Parameters:")
print(f"5^2 = {power(5)}")
print(f"5^3 = {power(5, 3)}")

# 4. Function with Variable Arguments
def sum_all(*args):
    """Sum any number of arguments"""
    total = 0
    for num in args:
        total += num
    return total

print("\n4. Variable Arguments (*args):")
print(f"Sum of 1,2,3,4,5 = {sum_all(1, 2, 3, 4, 5)}")

# 5. Function with Keyword Arguments
def display_info(**kwargs):
    """Display information from keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\n5. Keyword Arguments (**kwargs):")
display_info(name="Parth", age=25, city="Jaipur")

# 6. Lambda Functions
print("\n6. Lambda Functions:")
square = lambda x: x ** 2
print(f"Square of 7: {square(7)}")

multiply = lambda x, y: x * y
print(f"5 * 6 = {multiply(5, 6)}")

# 7. Higher-Order Functions
def apply_operation(numbers, operation):
    """Apply a function to each number in a list"""
    return [operation(num) for num in numbers]

print("\n7. Higher-Order Functions:")
numbers = [1, 2, 3, 4, 5]
squared = apply_operation(numbers, lambda x: x ** 2)
print(f"Original: {numbers}")
print(f"Squared: {squared}")

# 8. Recursive Function
def factorial(n):
    """Calculate factorial recursively"""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("\n8. Recursive Function:")
print(f"Factorial of 5: {factorial(5)}")

# 9. Function Returning Multiple Values
def calculate_stats(numbers):
    """Calculate and return multiple statistics"""
    total = sum(numbers)
    avg = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total, avg, maximum, minimum

print("\n9. Multiple Return Values:")
data = [10, 20, 30, 40, 50]
total, avg, maximum, minimum = calculate_stats(data)
print(f"Data: {data}")
print(f"Total: {total}, Average: {avg}, Max: {maximum}, Min: {minimum}")

# 10. Docstrings and Help
def area_of_circle(radius):
    """
    Calculate the area of a circle.
    
    Parameters:
    radius (float): The radius of the circle
    
    Returns:
    float: The area of the circle
    """
    import math
    return math.pi * radius ** 2

print("\n10. Function with Docstring:")
print(f"Area of circle (radius=5): {area_of_circle(5):.2f}")
print("\nFunction documentation:")
print(area_of_circle.__doc__)

print("\n=== Functions Demo Complete ===")
