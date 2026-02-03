# Write a program to filter the list of numbers which are divisible by 5 

list1 = [1 , 23 , 10 , 20 , 25 , 35 , 30]
def divisible_by_5(n):
    if(n % 5 == 0):
        return True
    return False
list_divisible_by_5 = filter(divisible_by_5 , list1)
print(list(list_divisible_by_5))


# One liner : 
list_divisible_by_5 =  [x for x in list1 if x % 5 == 0]
print(list_divisible_by_5)

