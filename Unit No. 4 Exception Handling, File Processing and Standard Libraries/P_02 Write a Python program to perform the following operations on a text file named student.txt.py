# Open file in write mode
file = open("student.txt", "w")

# Accept student details
name = input("Enter student name: ")
roll = input("Enter roll number: ")
course = input("Enter course: ")

# Write details
file.write("Student Name: " + name + "\n")
file.write("Roll Number: " + roll + "\n")
file.write("Course: " + course + "\n")

file.close()

print("Student details saved successfully")

# Open file in append mode
file = open("student.txt", "a")

file.write("\nStudent Name: Amit\n")
file.write("Roll Number: 102\n")
file.write("Course: BCA\n")

file.close()

print("Additional record added successfully")

# Read complete file
file = open("student.txt", "r")

print("\nComplete File Contents:")
print(file.read())

file.close()

# Read line by line
file = open("student.txt", "r")

print("Reading Line by Line:")

for line in file:
    print(line.strip())

file.close()

# OUTPUT:
# Enter student name: Rahul
# Enter roll number: 101
# Enter course: MCA
# Student details saved successfully
# Additional record added successfully
#
# Complete File Contents:
# Student Name: Rahul
# Roll Number: 101
# Course: MCA
#
# Student Name: Amit
# Roll Number: 102
# Course: BCA
#
# Reading Line by Line:
# Student Name: Rahul
# Roll Number: 101
# Course: MCA
# Student Name: Amit
# Roll Number: 102
# Course: BCA
