
# Function to calculate student result
def student_result(name, *args, **kwargs):

    total = sum(args)
    average = total / len(args)
    highest = max(args)

    print("\n----- STUDENT RESULT -----")
    print("Student Name:", name)

    # Display additional information
    for key, value in kwargs.items():
        print(key, ":", value)

    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Highest Marks:", highest)

    return total, average, highest


# Calling function
student_result(
    "Rahul",
    85, 90, 78, 95, 88,
    Roll_No=101,
    Class="MCA",
    Subjects="Python, Java, DBMS, SQL, Maths"
)






----- STUDENT RESULT -----
Student Name: Rahul
Roll_No : 101
Class : MCA
Subjects : Python, Java, DBMS, SQL, Maths
Total Marks: 436
Average Marks: 87.2
Highest Marks: 95
