def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

num = int(input("Enter a number: "))

print("Factorial:", factorial(num))

terms = int(input("Enter number of Fibonacci terms: "))

print("Fibonacci Series:")
for i in range(terms):
    print(fibonacci(i), end=" ")

# OUTPUT:
# Enter a number: 5
# Factorial: 120
# Enter number of Fibonacci terms: 7
# Fibonacci Series:
# 0 1 1 2 3 5 8
