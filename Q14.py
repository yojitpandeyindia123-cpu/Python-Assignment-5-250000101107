s=input("Enter some text:: ")
with open("user.txt","w") as f:
    f.write(s)
print("Text stored in the file")
