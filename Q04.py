with open("sample.txt","r") as f:
    s=f.readline()
    while s:
        print(s,end="")
        s=f.readline()
