"""
Fibonacci Series (Recursive) - Core Function
------------------------------------------------
Defines a recursive Fibonacci function and prints the n-th term entered by
the user. This is the base building block reused (with fresh copies) by:
  - 07_fibonacci_descending_order.py
  - 08_fibonacci_ascending_order.py
  - 09_fibonacci_membership_checker.py

Concepts demonstrated: recursion, memoization hooks.

Note kept from the original script: the line `lru_cache` above the function
was intended to be the `@lru_cache` decorator (from functools) to speed up
repeated recursive calls, but the original code is missing the `@` symbol,
so it currently does nothing (it's just a no-op reference to the imported
name). Kept unchanged here to preserve the original code exactly; adding
the `@` would be a nice future optimization.
"""
from functools import lru_cache
lru_cache
def fibonacci_series(n):
    if n==0:
        return(0)
    elif n==1:
        return(1)
    else:
       return(fibonacci_series(n-1)+fibonacci_series(n-2))
n=int(input('Enter the value of the term to where you want to see the Fibonacci Series(Starting from "zero") : '))
print(fibonacci_series(n))
