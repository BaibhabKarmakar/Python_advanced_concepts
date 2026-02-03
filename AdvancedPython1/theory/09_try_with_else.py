try : 
    a = int(input("Enter a : "))
    print(a)
# except ValueError as v : 
#     print("This is a custom value error : ")
#     print(v)
except Exception as e : 
    print(e)
else:
    print("I am inside else block of the code!")

print("Thank You!")

# If try block sucessfully passed then only it will go for else block otherwise not . 
