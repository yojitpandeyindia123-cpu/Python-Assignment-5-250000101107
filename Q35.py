w=input("Enter a word to search:: ")
with open("sample.txt","r") as f:
    re=f.read()
    res=re.split()
if w in res:
    print("The word exists in the file")
else:
    print("The word does not exist in the file")
