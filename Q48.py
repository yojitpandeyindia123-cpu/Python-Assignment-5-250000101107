import os
n=input("Enter the file name:: ")
if os.path.exists(n):
    print("The file exists")
    print("Size in bytes:",os.path.getsize(n))
else:
    print("The file does not exist")
