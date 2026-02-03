# Write a program to open 3 files '1.txt' , '2.txt' , '3.txt' if any these files are not present , a message without exiting the program must be printed prompting the same . 


files = ["1.txt" , "2.txt" , "3.txt"]
for file in files : 
    try:
        open(file).close()
        print(f"{file} existed!")
    except FileNotFoundError:
        print(f"{file} is not found!")
