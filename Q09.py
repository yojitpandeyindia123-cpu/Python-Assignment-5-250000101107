w=input("Enter a word:: ")
with open("sample.txt","r") as f:
    for s in f:
        if w in s:
            print(s,end="")
