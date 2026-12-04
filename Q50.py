import os
with open("temporary.txt","w") as f:
    f.write("This is a temporary file")
f=open("temporary.txt","r")
print(f.read())
f.close()
os.remove("temporary.txt")
print("File deleted successfully")
