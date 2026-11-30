try:
    number = int("100")
except ValueError:
    print("Invalid input")
else:
    print("Conversion successful")
finally:
    print("Execution completed")
"""Practice 1
Task: Create a program that:
1. Takes a number as a string: "50".
2. Converts it into an integer.
3. Divides it by zero.
4. Handles the ZeroDivisionError.
5. Prints "Program completed" using finally."""
number = "50"
try:
    number = int(number)/0
except ZeroDivisionError:
    print("Invalid input")
else:
    print("Conversion successful")
finally:
    print("Execution completed")