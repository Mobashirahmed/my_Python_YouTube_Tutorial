"""
========================================================
Program Name : User Input Display Program
Author       : Mobashir Ahmed
Language     : Python 3
========================================================

QUESTION:
---------
    Write a Python program to take user input and display it.

OBJECTIVE:
----------
    Learn how to:
        1. Take input from the user
        2. Store input in variables
        3. Display output using print()

EXAMPLE:
--------
    Input:
        Enter your name: Mobashir

    Output:
        Your name is: Mobashir

LOGIC:
------
    1. Ask the user to enter data
    2. Store the data in a variable
    3. Print the stored data

ALGORITHM:
----------
    Step 1: Start the program
    Step 2: Ask user for input
    Step 3: Store input in variable
    Step 4: Display the input
    Step 5: End the program
========================================================
"""
# 1) Basic user input program
# Taking input from user
name = input("Enter your name: ")

# Displaying the entered value
print("Your name is:", name)

# 2) Using Formatted String (f-string)
# Taking input from user
name = input("Enter your name: ")

#display using f-string
print(f"Welcome, {name}!")

# 3) Using String Concatenation
# User input
name = input("Enter your name: ")

# Concatenation method
print("Hello " + name)

"""
4) Taking Integer Input

Program to take integer input
"""

#input() returns string by default
#int() converts string into integer

age = int(input("Enter your age: "))

print("Your age is:", age)

# -----------------------------
# THANK YOU
# -------------------------------