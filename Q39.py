with open("sample.txt","r") as f:
    s=f.read()
with open("reverse.txt","w") as f:
    f.write(s[::-1])
print("Reversed content written to another file")
