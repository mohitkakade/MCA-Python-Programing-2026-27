import sys

if len(sys.argv) != 4:
    print("Usage: python P_05.py number1 number2 operator")

else:
    a = float(sys.argv[1])
    b = float(sys.argv[2])
    operator = sys.argv[3]

    if operator == "+":
        result = a + b

    elif operator == "-":
        result = a - b

    elif operator == "*":
        result = a * b

    elif operator == "/":
        if b != 0:
            result = a / b
        else:
            result = "Division by zero is not allowed"

    else:
        result = "Invalid operator"

    print("First Number:", a)
    print("Second Number:", b)
    print("Operator:", operator)
    print("Result:", result)

# COMMAND:
# python P_05.py 10 5 +

# OUTPUT:
# First Number: 10.0
# Second Number: 5.0
# Operator: +
# Result: 15.0

# COMMAND:
# python P_05.py 10 5 "*"

# OUTPUT:
# First Number: 10.0
# Second Number: 5.0
# Operator: *
# Result: 50.0
