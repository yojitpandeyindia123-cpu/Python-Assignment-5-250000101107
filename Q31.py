c=0
with open("sample.txt","r") as f:
    for ch in f.read().lower():
        if ch in "aeiou":
            c+=1
print("Number of vowels:",c)
