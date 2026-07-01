"""
========================================================
Program Name : Square of a Number
Language     : Python 3
========================================================

QUESTION:
---------
    Write a Python program to find the square of a number.

OBJECTIVE:
----------
    1. Learn variables
    2. Learn multiplication operator
    3. Display output

EXAMPLE:
--------
    Input:
    Number = 5

    Output:
    Square = 25

LOGIC:
------
    Square = Number × Number

ALGORITHM:
----------
    Step 1: Start
    Step 2: Store a number
    Step 3: Multiply the number by itself
    Step 4: Display the result
    Step 5: End
========================================================
"""

# 1) Square of a constant number
number = 5
square = number * number
print("Square = ", square)

# 2) Square of User Input
number = int(input("Your Number: "))
square = number * number
print("Square = ", square)

# 3) using *=
number = int(input("Enter a number: "))
number *= number
print("Square =", number)

# 4) Using float numbers
number = float(input("Enter number: "))
square = number * number
print("Square =", square)

# 5) Using Exponent Operator (**)
number = int(input("Enter number: "))
square = number ** 2
print("Square =", square)

# 6) Using pow() Function
number = int(input("Enter number: "))
square = pow(number, 2)
print("Square =", square)

# 7) Using math.pow()
import math
number = int(input("Enter a number: "))
square = math.pow(number, 2)
print("Square =", square)

# 8) Using f-string
number = int(input("Enter a number: "))
print(f"Square of {number} = {number**2}")

# 9) One-line Program
print("Square =", int(input("Enter a number:"))**2)

"""
    ++++++++++++++++++++++++++++++++++++++++++++++++
                THANK YOU
    ++++++++++++++++++++++++++++++++++++++++++++++++
"""