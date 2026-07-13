"""
Fibonacci Series - Ascending Order (for loop)
---------------------------------------------------
Prints the Fibonacci sequence from term 0 up to the n-th term, using a
for loop.

Concepts demonstrated: for loops, `range()`.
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

# For ascending order use for_loop code.
for x in range (0,n+1):
    print(fibonacci_series(x))
    x=x+1
