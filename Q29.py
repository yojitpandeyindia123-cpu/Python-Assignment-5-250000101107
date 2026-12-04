p=int(input("Enter the file pointer position:: "))
with open("sample.txt","r") as f:
    f.seek(p)
    print(f.read())
