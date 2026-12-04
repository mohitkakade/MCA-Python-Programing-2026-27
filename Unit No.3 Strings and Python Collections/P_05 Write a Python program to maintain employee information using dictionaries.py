# Create employee dictionary
employee = {
    101: {
        "Name": "Rahul",
        "Department": "IT",
        "Salary": 50000
    },
    102: {
        "Name": "Amit",
        "Department": "HR",
        "Salary": 30000
    },
    103: {
        "Name": "Priya",
        "Department": "Finance",
        "Salary": 60000
    }
}

print("Employee Details:", employee)

# Add employee
employee[104] = {
    "Name": "Neha",
    "Department": "IT",
    "Salary": 45000
}

print("\nAfter Adding:", employee)

# Update employee salary
employee[102]["Salary"] = 35000

print("\nAfter Updating:", employee)

# Delete employee
del employee[104]

print("\nAfter Deleting:", employee)

# Display keys, values and items
print("\nEmployee IDs:", employee.keys())
print("Employee Records:", employee.values())
print("Key-Value Pairs:", employee.items())

# Search employee using ID
search_id = 101

if search_id in employee:
    print("\nEmployee Found:", employee[search_id])
else:
    print("\nEmployee Not Found")

# Dictionary comprehension
salary_limit = 40000

high_salary = {
    emp_id: details
    for emp_id, details in employee.items()
    if details["Salary"] > salary_limit
}

print("\nEmployees Earning Above 40000:", high_salary)

# OUTPUT:
# Employee Found: {'Name': 'Rahul', 'Department': 'IT', 'Salary': 50000}
# Employees Earning Above 40000: {101: {'Name': 'Rahul', 'Department': 'IT', 'Salary': 50000}, 103: {'Name': 'Priya', 'Department': 'Finance', 'Salary': 60000}}
