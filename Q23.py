with open("append.txt","a") as f:
    print("File mode:",f.mode)
    f.write("Append it\n")
print("Data added to the file")
