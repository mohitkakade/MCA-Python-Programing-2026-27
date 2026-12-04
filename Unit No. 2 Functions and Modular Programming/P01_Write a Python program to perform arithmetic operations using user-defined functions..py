def add(a, b, operation="Addition"):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

# Positional arguments
print("Addition:", add(10, 5))

# Keyword arguments
print("Subtraction:", subtract(a=10, b=5))

print("Multiplication:", multiply(10, 5))

print("Division:", divide(10, 5))


Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
