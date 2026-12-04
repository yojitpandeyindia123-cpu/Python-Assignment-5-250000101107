import os
n=input("Enter the directory name or a dot for the current directory:: ")
for s in os.listdir(n):
    if os.path.isfile(os.path.join(n,s)):
        print(s)
