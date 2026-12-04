u=0
lw=0
with open("sample.txt","r") as f:
    for ch in f.read():
        if ch.isupper():
            u+=1
        elif ch.islower():
            lw+=1
print("Number of uppercase letters:",u)
print("Number of lowercase letters:",lw)
