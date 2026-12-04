w=input("Enter a word:: ")
with open("sample.txt","r") as f:
    re=f.read()
    res=re.split()
print("Number of occurrences:",res.count(w))
