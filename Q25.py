with open("write_read.txt","w+") as f:
    f.write("Old gone but read this")
    f.seek(0)
    print(f.read())
