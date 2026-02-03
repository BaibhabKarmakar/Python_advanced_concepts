# A list contains the multiplication of table of 7 . Write the program to convert it into vertical string of same numbers . 

table_of_7 = list(str(7*i) for i in range(1 , 11))

# for i in table_of_7 : 
#     print(i)

print("\n".join(table_of_7))