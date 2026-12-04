with open("write.txt","w") as f:
    print("File mode:",f.mode)
    f.write("Writing this rn")
print("Data written to the file")
