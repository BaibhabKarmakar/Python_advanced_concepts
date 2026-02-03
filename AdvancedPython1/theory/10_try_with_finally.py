def main() : 
    try : 
        a = int(input("Enter a : "))
        print(a)
        return 

    except Exception as e : 
        print(e)
        return 
    
    # but finally will work for this also whether the code was retuned or not inside a function!
    finally:
        print("I am inside finally ")
    
    # print("Thank you!") # Unreachable code right? because for every possible situation something is returned before the print block starts

main()