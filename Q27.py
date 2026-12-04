with open("sample.txt","r") as f:
    print("Position before reading:",f.tell())
    f.read(5)
    print("Position after reading:",f.tell())
