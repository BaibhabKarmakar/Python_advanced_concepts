# Write a program to print third , fifth and seventh element from a list using enumerate function . 

list = [1 , 34 , 56 , 23 , 43 , 76 , 108 , 110]

for index , n in enumerate(list):
    if index in (2 , 4 , 6):
        print(f"The {index+1}th value is : {list[index]}")