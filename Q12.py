nums=["Rahul","Priya","Aman","Neha","Rohit"]
with open("students.txt","w") as f:
    for n in nums:
        f.write(n+"\n")
print("Student names written to the file")
