a = 89 # global variable a 

def fun():
    global a # we are indicating the varibale as a global variable that is defined earlier . 
    a = 3 # indicated global variable changed to the value 3 from 89 
    print(a)

fun() # a = 3 if not exist the line (global a)
print(a) # 3 as the global variable now changed to 3 


