n = int(input("Enter number of elements: "))
numbers = []

for i in range(n):
    value = int(input("Enter number: "))
    numbers.append(value)

print("Original List:", numbers)

# Insert element
position = int(input("Enter position to insert: "))
value = int(input("Enter value to insert: "))
numbers.insert(position, value)

print("After Insert:", numbers)

# Remove element at specified position
position = int(input("Enter position to remove: "))
removed = numbers.pop(position)

print("Removed Element:", removed)
print("After Remove:", numbers)

# Append and extend
numbers.append(60)
numbers.extend([70, 80])

print("After Append and Extend:", numbers)

# Sort ascending
numbers.sort()
print("Ascending Order:", numbers)

# Sort descending
numbers.sort(reverse=True)
print("Descending Order:", numbers)

# Reverse list
numbers.reverse()
print("Reversed List:", numbers)

# Maximum, minimum and sum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))

# Concatenation and repetition
print("Concatenation:", numbers + [90, 100])
print("Repetition:", numbers * 2)

# Indexing and membership
print("First Element:", numbers[0])
print("Is 20 Present:", 20 in numbers)

# List comprehension
even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]
squares = [x * x for x in numbers]

print("Even Numbers:", even)
print("Odd Numbers:", odd)
print("Squares:", squares)

# OUTPUT:
# Enter number of elements: 4
# Enter number: 10
# Enter number: 20
# Enter number: 30
# Enter number: 40
# Original List: [10, 20, 30, 40]
# Enter position to insert: 1
# Enter value to insert: 15
# After Insert: [10, 15, 20, 30, 40]
# Enter position to remove: 1
# Removed Element: 15
# After Remove: [10, 20, 30, 40]
# After Append and Extend: [10, 20, 30, 40, 60, 70, 80]
# Ascending Order: [10, 20, 30, 40, 60, 70, 80]
# Descending Order: [80, 70, 60, 40, 30, 20, 10]
# Reversed List: [10, 20, 30, 40, 60, 70, 80]
# Maximum: 80
# Minimum: 10
# Sum: 310
# Concatenation: [10, 20, 30, 40, 60, 70, 80, 90, 100]
# Repetition: [10, 20, 30, 40, 60, 70, 80, 10, 20, 30, 40, 60, 70, 80]
# First Element: 10
# Is 20 Present: True
# Even Numbers: [10, 20, 30, 40, 60, 70, 80]
# Odd Numbers: []
# Squares: [100, 400, 900, 1600, 3600, 4900, 6400]
