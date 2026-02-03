# Write a program to find the maximum of a numbers in a list using reduce function : 

from functools import reduce 
list1 = [1 , 2 , 3 , 24 , 546 , 32 , 21 , 90]
def maximum(a , b):
    if(a > b):
        return a
    else : 
        return b


maximum_result = reduce(maximum , list1)
print(f"The maximum of these numbers in the list is : {maximum_result}")