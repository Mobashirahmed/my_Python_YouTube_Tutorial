"""
========================================================
Program Name : Swap two variables
Language     : Python 3
========================================================

QUESTION:
---------
    Write a Python program to swap two variables.
"""

# 1) Using a Temporary Variable
# Assign Values
# a = 10
# b = 20

# Or You can take user input
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
#
# print("Before Swapping")
# print("a=",a)
# print("b=",b)

"""
LOGIC:
    1. Store the value of 'a' in a temporary variable.
    2. Copy the value of 'b' into 'a'.
    3. Copy the stored value (temp) into 'b'.
"""

# temp = a
# a = b
# b = temp
#
# print("\nAfter Swapping")
# print("a=",a)
# print("b=",b)

# WITHOUT TEMPORARY VARIABLE
# 2) Tuple Unpacking
# a = 10
# b = 20
#
# print("Before Swapping")
# print("a=",a)
# print("b=",b)

"""
LOGIC:
    Python allows multiple assignment.
    The values on the right side are evaluated first
    then assigned simultaneously.
"""

# a, b = b, a
# print("\nAfter Swapping")
# print("a=",a)
# print("b=",b)

# 3) List Unpacking
# a = 10
# b = 20
#
# print("Before:", a,b)
#
# # Create list in reverse order
# [a,b] = [b,a]
#
# print("After:", a,b)

# 4) Using Addition and Substraction
# a = 10
# b = 20
#
# print("Before Swapping")
# print(a,b)

"""
    LOGIC:
        1. Add both numbers and store in a.
        2. Find original a using substraction
        3. Find original b using substraction
"""

# a = a+b
# b = a-b
# a = a-b
#
# print("After Swapping")
# print(a,b)

# 5) Using Multiplication and Division
# a=10
# b=20
# print("Before Swapping")
# print(a,b)

"""
    LOGIC:
        Multiply both values.
        Recover each value using division.
        
        NOTE:
            Do not use this method if either value is 0,
            because dis=vision by zero is undefined.
"""

# a = a*b
# b = a/b
# a = a/b
# print("After Swapping")
# print(int(a),int(b))

# Using Bitwise XOR
a = 10
b = 20

print("Before Swap")
print(a,b)

"""
    LOGIC:
        XOR has a special property:
        x ^ x = 0
        x ^ 0 = x
        
        Applying XOR three times swaps the values
        without using an extra variable.
        Works only with integers.
"""

a = a^b
b = a^b
a = a^b

print("After Swap")
print(a,b)

"""
    ==========================================================================================================
                                            THANK YOU
    ==========================================================================================================
"""