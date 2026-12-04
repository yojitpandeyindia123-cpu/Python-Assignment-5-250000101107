c=input("Enter a character:: ")
with open("sample.txt","r") as f:
    for s in f:
        if s.startswith(c):
            print(s,end="")
