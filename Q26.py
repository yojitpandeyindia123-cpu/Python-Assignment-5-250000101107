with open("append_read.txt","a+") as f:
    f.write("Old is gold\n")
    f.seek(0)
    print(f.read())
