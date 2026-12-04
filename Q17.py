with open("sample.txt","r") as f:
    s=f.read()
with open("copy.txt","w") as f:
    f.write(s)
print("File copied successfully")
