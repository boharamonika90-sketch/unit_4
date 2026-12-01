"""
    40.Write a program to perform file pointer 
    operations using seek and tell methods.
"""
f = open("demo.txt", "w")
f.write("Python Programming")
f.close()

f = open("demo.txt", "r")

print("Current Position:", f.tell())

print("Data:", f.read(6))

print("Position:", f.tell())

f.seek(0)

print("After seek:", f.tell())

print("Complete Data:", f.read())

f.close()
