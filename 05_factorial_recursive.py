"""
Factorial Calculator (Recursive)
-----------------------------------
Calculates the factorial of a user-provided number using recursion.

Concepts demonstrated: recursion, base cases, user input.
"""
def factorial(a):
    if a==0 or a==1:
        return 1
    else:
        return a*factorial(a-1)
n = int(input("Enter the value to find factorial : "))
print (factorial(n))
