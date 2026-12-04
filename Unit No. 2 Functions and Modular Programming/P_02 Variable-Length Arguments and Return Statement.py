def student_result(name, *marks, **details):
    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    print("Student Name:", name)
    print("Roll Number:", details["roll"])
    print("Class:", details["class"])

    return total, average, highest


total, average, highest = student_result(
    "Rahul", 85, 90, 78, 95,
    roll=101,
    **{"class": "MCA"}
)

print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)


Student Name: Rahul
Roll Number: 101
Class: MCA
Total Marks: 348
Average Marks: 87.0
Highest Marks: 95
