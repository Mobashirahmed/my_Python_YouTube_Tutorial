"""
========================================================
Program Name : Addition in Python
Language     : Python 3
========================================================

QUESTION:
---------
    Write a Python program to add two numbers.

OBJECTIVE:
----------
    Learn how to:
        1. Store values in variables
        2. Use the + operator
        3. Display output

EXAMPLE:
--------
    First Number : 10
    Second Number: 20

    Output:
    Sum = 30

LOGIC:
------
    1. Store two numbers.
    2. Add them.
    3. Print the result.

ALGORITHM:
----------
    Step 1: Start
    Step 2: Declare two variables
    Step 3: Add them
    Step 4: Display result
    Step 5: End
========================================================
"""

# 1) Add two constant Numbers
# Variables
num1 = 10
num2 = 20

# Addition
sum = num1 + num2

# Output
print("Sum:", sum)

# 2) Adding User Input Values
num1= int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

sum = num1 + num2
print("Sum:", sum)

# 3) Using f-string
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

sum = num1 + num2
print(f"{num1} + {num2} = {sum}")

# 4) One-line Program
print("Sum =", int(input("First Number:")) + int(input("Second Number:")))


#  +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#                       THANK YOU
#--------------------------------------------------------------------------


