
# Function for Addition
def addition(a, b, operation="Addition"):
    return a + b

# Function for Subtraction
def subtraction(a, b, operation="Subtraction"):
    return a - b

# Function for Multiplication
def multiplication(a, b, operation="Multiplication"):
    return a * b

# Function for Division
def division(a, b, operation="Division"):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not allowed"

# Positional arguments
print("Addition:", addition(10, 5))

# Keyword arguments
print("Subtraction:", subtraction(a=10, b=5))

# Default arguments
print("Multiplication:", multiplication(10, 5))

# Keyword and default arguments
print("Division:", division(b=5, a=10))




Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
