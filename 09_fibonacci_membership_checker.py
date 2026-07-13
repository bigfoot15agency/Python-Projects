"""
Fibonacci Series - Membership Checker
--------------------------------------------
Builds the Fibonacci sequence as a list up to a chosen number of terms, then
checks whether a user-provided value exists in that list and, if so, at
which position.

Concepts demonstrated: list comprehensions, `.index()`, membership testing.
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

# If you want the Fibonacci Series in the form of a list then use the below code.
a=int(input('Enter the value you want to verify being in the Fibonacci Series : '))
list=[fibonacci_series(x) for x in range(0,a+1)]
if a in list:
    print(f"Yes,{a} is in the Fibonacci Series and it is at the {list.index(a)+1}th place.")
else:
    print(f"No,{a} is not in the Fibonacci Series.")
