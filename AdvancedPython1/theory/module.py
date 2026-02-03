def myFun():
    print("Hello world!")

# If the code is directly excuted by it's own file : 
if __name__ == "__main__":
    print("We are directly running this code!")
    myFun()
    print(__name__)