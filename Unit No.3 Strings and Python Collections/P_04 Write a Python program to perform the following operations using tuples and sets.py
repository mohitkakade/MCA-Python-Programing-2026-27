# Create tuple
roll_numbers = (101, 102, 103, 104, 105)

print("Student Roll Numbers:", roll_numbers)

# Tuple indexing and slicing
print("First Roll Number:", roll_numbers[0])
print("Last Roll Number:", roll_numbers[-1])
print("Sliced Tuple:", roll_numbers[1:4])

# Tuple concatenation
new_tuple = roll_numbers + (106, 107)
print("Concatenated Tuple:", new_tuple)

# Create two sets
course_a = {101, 102, 103, 104}
course_b = {103, 104, 105, 106}

print("Course A:", course_a)
print("Course B:", course_b)

# Set operations
print("Union:", course_a | course_b)
print("Intersection:", course_a & course_b)
print("Difference:", course_a - course_b)
print("Symmetric Difference:", course_a ^ course_b)

# Subset and superset
print("Is Subset:", {101, 102}.issubset(course_a))
print("Is Superset:", course_a.issuperset({101, 102}))

# Add and remove elements
course_a.add(107)
print("After Adding:", course_a)

course_a.remove(107)
print("After Removing:", course_a)

# Set comprehension
squares = {x * x for x in range(1, 11) if x % 2 == 0}

print("Squares of Even Numbers:", squares)

# OUTPUT:
# Student Roll Numbers: (101, 102, 103, 104, 105)
# First Roll Number: 101
# Last Roll Number: 105
# Sliced Tuple: (102, 103, 104)
# Concatenated Tuple: (101, 102, 103, 104, 105, 106, 107)
# Course A: {101, 102, 103, 104}
# Course B: {103, 104, 105, 106}
# Union: {101, 102, 103, 104, 105, 106}
# Intersection: {103, 104}
# Difference: {101, 102}
# Symmetric Difference: {101, 102, 105, 106}
# Is Subset: True
# Is Superset: True
# After Adding: {101, 102, 103, 104, 107}
# After Removing: {101, 102, 103, 104}
# Squares of Even Numbers: {4, 16, 36, 64, 100}
