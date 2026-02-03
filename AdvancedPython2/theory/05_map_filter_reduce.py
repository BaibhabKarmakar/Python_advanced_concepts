# Map Function :

l = [1 , 2 , 3 , 4 , 5]
square = lambda x : x*x
sqList = map(square , l)
print(list(sqList)) 

# Filter Function : 
list1 = [1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10]

def even(n):
    if(n % 2 == 0):
        return True
    return False

onlyEven = filter(even , list1)
print(list(onlyEven))

# Reduce Function : 

from functools import reduce

def sum(a , b):
    return a+b
def mul(a , b):
    return a*b
print(reduce(sum , list1))
print(reduce(mul , list1))