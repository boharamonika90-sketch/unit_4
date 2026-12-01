"""
    39.Write a program to read and write data into a 
    file using different file modes. 
"""
# Write mode
f = open("demo.txt", "w")
f.write("Welcome to Python Programming")
f.close()

# Read mode
f = open("demo.txt", "r")
print("File Content:", f.read())
f.close()

# Append mode
f = open("demo.txt", "a")
f.write("\nLearning File Handling")
f.close()

# Read updated file
f = open("demo.txt", "r")
print(f.read())
f.close()

# Exclusive creation mode
try:
    f = open("newfile.txt", "x")
    f.write("New File Created")
    f.close()
except FileExistsError:
    print("File already exists")
