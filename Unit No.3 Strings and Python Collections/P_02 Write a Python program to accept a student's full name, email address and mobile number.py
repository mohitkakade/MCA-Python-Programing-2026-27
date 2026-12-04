name = input("Enter full name: ")
email = input("Enter email address: ")
mobile = input("Enter mobile number: ")

# Extract first and last name using slicing
space = name.find(" ")

first_name = name[:space]
last_name = name[space + 1:]

print("First Name:", first_name)
print("Last Name:", last_name)

# Reverse name
print("Reversed Name:", name[::-1])

# Extract username and domain
username, domain = email.split("@")

print("Email Username:", username)
print("Email Domain:", domain)

# Extract last four digits
print("Last Four Digits:", mobile[-4:])

# Positive and negative indexing
print("First Character:", name[0])
print("Last Character:", name[-1])

# String formatting
print(f"Student Name: {name}")
print("Email: {}".format(email))
print("Mobile Number: %s" % mobile)

# OUTPUT:
# Enter full name: Rahul Sharma
# Enter email address: rahul@gmail.com
# Enter mobile number: 9876543210
# First Name: Rahul
# Last Name: Sharma
# Reversed Name: amrahS luhaR
# Email Username: rahul
# Email Domain: gmail.com
# Last Four Digits: 3210
# First Character: R
# Last Character: a
# Student Name: Rahul Sharma
# Email: rahul@gmail.com
# Mobile Number: 9876543210
