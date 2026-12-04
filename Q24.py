with open("update.txt","r+") as f:
    print(f.read())
    f.write("This is read and write mode\n")
    f.seek(0)
    print(f.read())
