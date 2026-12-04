import os
n=input("Enter the path:: ")
if os.path.isfile(n):
    print("The path represents a file")
elif os.path.isdir(n):
    print("The path represents a directory")
else:
    print("The path does not exist")
