"""
Average Calculator (using *args)
---------------------------------
Computes the average of any number of values passed into the function using
Python's variable-length argument syntax (*num).

Concepts demonstrated: *args, loops, basic arithmetic.
"""


def average(*num):
    sum=0
    for x in num:
       sum=sum+x
    return((sum)/len(num))
a=average(15,27,87,95,102)
print(a)
