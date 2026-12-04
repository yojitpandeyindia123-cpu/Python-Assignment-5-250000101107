with open("sample.txt","r") as f:
    print("Position before change:",f.tell())
    f.seek(7)
    print("Position after change:",f.tell())
    print(f.read())
