with open("sample.txt","r") as f:
    re=f.read()
    res=re.split()
print("Longest word:",max(res,key=len))
