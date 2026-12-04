try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    numbers = [10, 20, 30]
    index = int(input("Enter list index: "))

    print("List Element:", numbers[index])

except ZeroDivisionError:
    print("Error: Division by zero is not allowed")

except ValueError:
    print("Error: Enter valid numerical input")

except IndexError:
    print("Error: Invalid list index")

else:
    print("Division Result:", result)

finally:
    print("Finally block executed")

# Using raise
try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("Age must be 18 or above")

    print("You are eligible")

except ValueError as e:
    print("Error:", e)

# OUTPUT:
# Enter first number: 20
# Enter second number: 5
# Enter list index: 1
# List Element: 20
# Division Result: 4.0
# Finally block executed
# Enter your age: 16
# Error: Age must be 18 or above
