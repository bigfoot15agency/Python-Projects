"""
Fibonacci Series - Descending Order (while loop)
------------------------------------------------------
Prints the Fibonacci sequence from the n-th term down to 0, using a
while/else loop.

Concepts demonstrated: while loops, the while/else construct.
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

# For descending order, use while_loop code .
while fibonacci_series(n)>0:
    print (fibonacci_series(n))
    n=n-1
else:
    print(0)
