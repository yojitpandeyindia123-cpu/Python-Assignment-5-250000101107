import os
os.rename("notes.txt","renamed_notes.txt")
with open("renamed_notes.txt","r") as f:
    print(f.read())
