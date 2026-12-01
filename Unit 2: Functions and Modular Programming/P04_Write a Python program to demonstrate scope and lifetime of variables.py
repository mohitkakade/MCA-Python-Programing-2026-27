
# Global variable
x = 100

# Function to demonstrate global and local variables
def display():
    global x
    y = 50  # Local variable

    print("Global variable inside function:", x)
    print("Local variable inside function:", y)

    x = 200  # Modifying global variable

# Calling function
print("Global variable before function:", x)
display()
print("Global variable after function:", x)

# Lambda functions
square = lambda n: n * n
cube = lambda n: n * n * n
maximum = lambda a, b: a if a > b else b
addition = lambda a, b: a + b

# Display lambda results
print("\n----- LAMBDA FUNCTIONS -----")
print("Square of 5:", square(5))
print("Cube of 3:", cube(3))
print("Maximum of 10 and 20:", maximum(10, 20))
print("Addition of 10 and 20:", addition(10, 20))






Global variable before function: 100
Global variable inside function: 100
Local variable inside function: 50
Global variable after function: 200

----- LAMBDA FUNCTIONS -----
Square of 5: 25
Cube of 3: 27
Maximum of 10 and 20: 20
Addition of 10 and 20: 30
