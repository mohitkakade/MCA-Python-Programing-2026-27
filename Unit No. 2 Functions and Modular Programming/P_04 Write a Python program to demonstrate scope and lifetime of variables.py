# Global variable
x = 100

def display():
    # Local variable
    y = 50
    print("Global Variable:", x)
    print("Local Variable:", y)

def change():
    global x
    x = 200
    print("Modified Global Variable:", x)

print("Before Function Call:", x)

display()
change()

print("After Function Call:", x)

# Lambda functions
square = lambda n: n * n
cube = lambda n: n * n * n
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

print("Square:", square(5))
print("Cube:", cube(3))
print("Maximum:", maximum(10, 20))
print("Addition:", addition(10, 20))

# OUTPUT:
# Before Function Call: 100
# Global Variable: 100
# Local Variable: 50
# Modified Global Variable: 200
# After Function Call: 200
# Square: 25
# Cube: 27
# Maximum: 20
# Addition: 30
