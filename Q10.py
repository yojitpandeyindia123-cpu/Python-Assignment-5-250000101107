with open("sample.txt","r") as f:
    re=f.read()
    res=re.splitlines()
for s in res[::-1]:
    print(s)
