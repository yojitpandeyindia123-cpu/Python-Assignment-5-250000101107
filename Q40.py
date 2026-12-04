with open("sample.txt","r") as f:
    a=f.read()
with open("second.txt","r") as f:
    b=f.read()
with open("merged.txt","w") as f:
    f.write(a+b)
print("Files merged successfully")
