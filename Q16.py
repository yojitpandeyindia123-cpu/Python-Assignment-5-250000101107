with open("mode.txt","w") as f:
    f.write("First line\n")
with open("mode.txt","w") as f:
    f.write("Second line\n")
with open("mode.txt","r") as f:
    print("After write mode:")
    print(f.read())
with open("mode.txt","a") as f:
    f.write("Third line\n")
with open("mode.txt","r") as f:
    print("After append mode:")
    print(f.read())
