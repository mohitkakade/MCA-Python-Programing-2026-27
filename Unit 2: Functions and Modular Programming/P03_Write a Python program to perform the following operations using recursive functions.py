
# Recursive function to calculate factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Recursive function to generate Fibonacci series
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Input from user
num = int(input("Enter a number for factorial: "))
terms = int(input("Enter number of Fibonacci terms: "))

# Display factorial
if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial of", num, "is:", factorial(num))

# Display Fibonacci series
if terms <= 0:
    print("Enter a positive number of terms.")
else:
    print("Fibonacci Series:")
    for i in range(1, terms + 1):
        print(fibonacci(i), end=" ")




Enter a number for factorial: 5
Enter number of Fibonacci terms: 7

Factorial of 5 is: 120
Fibonacci Series:
0 1 1 2 3 5 8
