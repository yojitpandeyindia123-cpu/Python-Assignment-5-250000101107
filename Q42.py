import os
import time
n="sample.txt"
print("File name:",os.path.basename(n))
print("Complete path:",os.path.abspath(n))
print("Size in bytes:",os.path.getsize(n))
print("Last modified:",time.ctime(os.path.getmtime(n)))
