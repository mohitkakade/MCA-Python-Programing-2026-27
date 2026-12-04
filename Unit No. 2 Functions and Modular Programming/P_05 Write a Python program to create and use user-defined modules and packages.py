Project/
│
├── arithmetic.py
├── main.py
│
└── student/
    ├── __init__.py
    ├── details.py
    └── results.py

   #arithmetic.py
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

#student/details.py
def student_details():
    print("Student Name: Rahul")
    print("Course: MCA")

#student/results.py
def student_result():
    print("Total Marks: 450")
    print("Percentage: 90%")

#student/init.py
from .details import student_details
from .results import student_result

#main.py

# Import entire module
import arithmetic

print("Addition:", arithmetic.addition(10, 5))

# Import selected functions
from arithmetic import subtraction, multiplication, division

print("Subtraction:", subtraction(10, 5))
print("Multiplication:", multiplication(10, 5))
print("Division:", division(10, 5))

# Import package functions
from student import student_details, student_result

student_details()
student_result()
#-------------------------------------------------------------------------------------------------
# OUTPUT:
# Addition: 15
# Subtraction: 5
# Multiplication: 50
# Division: 2.0
# Student Name: Rahul
# Course: MCA
# Total Marks: 450
# Percentage: 90%

