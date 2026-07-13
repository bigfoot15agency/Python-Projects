"""
Nth Root Calculator
----------------------
Calculates the x-th root of a number n by raising it to the power of 1/x.

Concepts demonstrated: exponents, fractional powers, user-defined functions
with no parameters (values gathered via input() inside the function).
"""
def under_root():
    n=int(input("Enter to find it's power raised to 1/x : "))
    x=int(input("Enter the required value of x : "))
    print (n**(1/x))
under_root()
