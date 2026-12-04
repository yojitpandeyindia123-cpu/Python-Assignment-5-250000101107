with open("sample.txt","r") as f:
    s=f.read()
with open("uppercase.txt","w") as f:
    f.write(s.upper())
print("Uppercase text written to another file")
