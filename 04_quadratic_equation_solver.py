"""
Quadratic Equation Solver
---------------------------
Takes coefficients A, B and C of a quadratic equation (Ax^2 + Bx + C = 0)
from the user and prints both roots using the quadratic formula.

Concepts demonstrated: the `math` module, `math.sqrt()`, user input, basic
algebraic formulas in code.

Known limitation (kept as-is from the original script): the check
`if root == ValueError` does not actually catch imaginary roots, since it
compares the function object to the ValueError class rather than handling
an exception. A real negative-discriminant case will raise a ValueError at
the `math.sqrt()` call instead of being caught by this check. This is left
unchanged here to preserve the original logic, but would be a good
candidate for a future fix (e.g. wrapping the call in a try/except).
"""
import math
def root(a,b,c):
    sol1=((-b)+(math.sqrt((b**2)-(4*a*c))))/(2*a)
    sol2=((-b)-(math.sqrt((b**2)-(4*a*c))))/(2*a)
    print('THE ROOTS OF THE QUADRATIC EQUATION ARE',sol1,sol2)
if root==ValueError:
    print('ROOTS ARE IMAGINARY.')
a=int(input('Enter the value of A : '))
b=int(input('Enter the value of B : '))
c=int(input('Enter the value of C : '))
(root(a,b,c))
