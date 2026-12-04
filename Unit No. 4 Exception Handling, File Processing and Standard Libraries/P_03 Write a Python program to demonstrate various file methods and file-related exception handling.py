try:
    file = open("student.txt", "r")

    # Display file name and mode
    print("File Name:", file.name)
    print("File Mode:", file.mode)

    # Demonstrate read()
    print("\nUsing read():")
    file.seek(0)
    print(file.read())

    # Demonstrate readline()
    print("Using readline():")
    file.seek(0)
    print(file.readline())

    # Demonstrate readlines()
    print("Using readlines():")
    file.seek(0)
    print(file.readlines())

    # Demonstrate tell()
    print("Current Position:", file.tell())

    # Demonstrate seek()
    file.seek(0)
    print("Position After Seek:", file.tell())

    file.close()

except FileNotFoundError:
    print("Error: File not found")

except PermissionError:
    print("Error: Permission denied")

else:
    print("File operations completed successfully")

finally:
    print("File operation finished")

# OUTPUT (sample):
# File Name: student.txt
# File Mode: r
# Using read():
# Student Name: Rahul
# Roll Number: 101
# Course: MCA
#
# Using readline():
# Student Name: Rahul
#
# Using readlines():
# ['Student Name: Rahul\n', 'Roll Number: 101\n', 'Course: MCA\n']
# Current Position: 44
# Position After Seek: 0
# File operations completed successfully
# File operation finished
