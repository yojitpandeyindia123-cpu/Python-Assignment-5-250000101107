with open("sample.txt","r") as f:
    s=f.read()
    w=s.split()
print("Total number of words:",len(w))
