import os
n=input("Enter the file name:: ")
if os.path.isfile(n):
    print("The file exists")
else:
    print("The file does not exist")
