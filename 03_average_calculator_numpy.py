"""
Average Calculator (using NumPy + user input)
------------------------------------------------
Asks the user for a comma-separated list of numbers, converts them into a
NumPy array, and prints the mean.

Concepts demonstrated: user input parsing, `str.split()`, `map()`, NumPy
arrays, `.mean()`.

Requirements: pip install numpy
"""
import numpy as np

given = input("Enter the number you want to find average of wtih a comma in between : ")
given = list(given.split(","))
usable = list(map(int, given))
np_usable = np.array(usable)
print(f"Mean of {given} is {np_usable.mean()}")
