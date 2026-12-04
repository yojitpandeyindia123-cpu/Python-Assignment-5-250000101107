d=0
sp=0
with open("sample.txt","r") as f:
    for ch in f.read():
        if ch.isdigit():
            d+=1
        elif not ch.isalpha() and not ch.isspace():
            sp+=1
print("Number of digits:",d)
print("Number of special characters:",sp)
