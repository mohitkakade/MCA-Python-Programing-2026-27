_Modules_Packages/
│
├── arithmetic.py
├── main.py
│
└── student/
    ├── __init__.py
    ├── details.py
    └── results.py
  
  # 2. Program 1: Create arithmetic.py
  
# Arithmetic Module

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not allowed"


# Program 2: Create student/details.py


# Student Details Module

def student_details():
    print("Student Name: Rahul")
    print("Roll Number: 101")
    print("Course: MCA")
#4. Program 3: Create student/results.py

# Student Results Module

def student_result():
    marks = 85
    print("Marks:", marks)

    if marks >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")
#5. Program 4: Create student/init.py

# Initializing Student Package

from .details import student_details
from .results import student_result

#6. Program 5: Create main.py

# Import entire module
import arithmetic

print("Arithmetic Operations")
print("Addition:", arithmetic.add(10, 5))
print("Subtraction:", arithmetic.subtract(10, 5))
print("Multiplication:", arithmetic.multiply(10, 5))
print("Division:", arithmetic.divide(10, 5))

# Import selected functions
from arithmetic import add, multiply

print("\nSelected Functions")
print("Addition:", add(20, 10))
print("Multiplication:", multiply(20, 10))

# Import student package
import student

print("\nStudent Details")
student.student_details()

print("\nStudent Results")
student.student_result()





#output

Arithmetic Operations
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0

Selected Functions
Addition: 30
Multiplication: 200

Student Details
Student Name: Rahul
Roll Number: 101
Course: MCA

Student Results
Marks: 85
Result: Pass



