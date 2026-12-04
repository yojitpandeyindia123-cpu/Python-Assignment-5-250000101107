res=["First line\n","Second line\n","Third line\n"]
with open("lines.txt","w") as f:
    f.writelines(res)
print("Multiple lines written to the file")
