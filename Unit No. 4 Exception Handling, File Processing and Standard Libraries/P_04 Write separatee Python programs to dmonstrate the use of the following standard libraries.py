import math

num = 25

print("Square Root:", math.sqrt(num))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))
print("Ceiling:", math.ceil(4.3))
print("Floor:", math.floor(4.8))

# OUTPUT:
# Square Root: 5.0
# Factorial: 120
# Power: 8.0
# Ceiling: 5
# Floor: 4
#------------------------------------------------------------------------------------------------------
#Program 1: Math Module
import math

num = 25

print("Square Root:", math.sqrt(num))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))
print("Ceiling:", math.ceil(4.3))
print("Floor:", math.floor(4.8))

# OUTPUT:
# Square Root: 5.0
# Factorial: 120
# Power: 8.0
# Ceiling: 5
# Floor: 4
#-----------------------------------------------------------
#Program 2: Random Module
import random

# Generate random integer
print("Random Integer:", random.randint(1, 10))

# Select random element
numbers = [10, 20, 30, 40, 50]

print("Random Element:", random.choice(numbers))

# Shuffle list elements
random.shuffle(numbers)

print("Shuffled List:", numbers)

# OUTPUT (sample):
# Random Integer: 7
# Random Element: 30
# Shuffled List: [30, 10, 50, 20, 40]
#---------------------------------------------------------
#import random

# Generate random integer
print("Random Integer:", random.randint(1, 10))

# Select random element
numbers = [10, 20, 30, 40, 50]

print("Random Element:", random.choice(numbers))

# Shuffle list elements
random.shuffle(numbers)

print("Shuffled List:", numbers)

# OUTPUT (sample):
# Random Integer: 7
# Random Element: 30
# Shuffled List: [30, 10, 50, 20, 40]
#------------------------------------------------
#Program 3: Datetime Module
import datetime

# Current date and time
now = datetime.datetime.now()

print("Current Date and Time:",
      now.strftime("%Y-%m-%d %H:%M:%S"))

# Extract day, month and year
today = datetime.date.today()

print("Day:", today.day)
print("Month:", today.month)
print("Year:", today.year)

# Calculate date difference
date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 12, 4)

difference = date2 - date1

print("Date Difference:", difference.days, "days")

# OUTPUT (sample):
# Current Date and Time: 2026-12-04 11:00:00
# Day: 4
# Month: 12
# Year: 2026
# Date Difference: 337 days
