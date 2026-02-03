a = int(input("Enter a number : "))
b = int(input("Enter a 2nd number :"))

if(b == 0):
    raise ZeroDivisionError("Hey our program is not meant to divide numbers by zero!")
else :  
    print(f"the result of a/b is : {a/b}")


