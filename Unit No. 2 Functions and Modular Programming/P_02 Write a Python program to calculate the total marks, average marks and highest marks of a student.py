def calculate_marks(*marks):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)
    return total, average, highest

def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

name = input("Enter student name: ")
roll = input("Enter roll number: ")
student_class = input("Enter class: ")

n = int(input("Enter number of subjects: "))
marks = []

for i in range(n):
    mark = float(input("Enter marks: "))
    marks.append(mark)

total, average, highest = calculate_marks(*marks)

print("\nStudent Information:")
student_details(Name=name, Roll_Number=roll,
                Class=student_class)

print("\nStudent Result")
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Highest Marks: {highest}")

# OUTPUT:
# Enter student name: Rahul
# Enter roll number: 101
# Enter class: MCA
# Enter number of subjects: 3
# Enter marks: 80
# Enter marks: 90
# Enter marks: 70
#
# Student Information:
# Name : Rahul
# Roll_Number : 101
# Class : MCA
#
# Student Result
# Total Marks: 240.0
# Average Marks: 80.0
# Highest Marks: 90.0
