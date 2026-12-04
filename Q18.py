n=input("Enter the name:: ")
r=input("Enter the roll number:: ")
m=input("Enter the marks:: ")
with open("details.txt","w") as f:
    f.write("Name: "+n+"\n")
    f.write("Roll number: "+r+"\n")
    f.write("Marks: "+m+"\n")
print("Student details written to the file")
