"""
Prime Number Checker
------------------------
Checks whether a user-provided number is prime by counting its factors,
and prints out those factors.

Concepts demonstrated: generator expressions, tuples, `range()`, basic
number theory (factor counting).
"""
def Prime_Number(n):
    i=(range(1,n+1))
    x=tuple(a for a in i if n%a==0)
    if len(x)>=3:
        print(f"{n} is not Prime.")
    elif len(x)<3:
        print(f"{n} is Prime.")
    elif n==0:
        print("Entered number is zero.")
    else:
        print("Entered number is one.")
    print(f"Factors of {n} are {x}.")
n=int(input("Enter to check whether prime or not : "))
Prime_Number(n)
