try : 
    a = int(input("Enter a : "))
    print(a)
except ValueError as v : 
    print("This is a custom value error : ")
    print(v)
except Exception as e : 
    print(e)


print("Thank You!")