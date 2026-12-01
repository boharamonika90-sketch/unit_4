"""
    32.Write a program to demonstrate constructor 
    and destructor usage. 
"""
class Student:
    def __init__(self):
        print("Constructor Called")

    def display(self):
        print("Hello Student")

    def __del__(self):
        print("Destructor Called")

s1 = Student()
s1.display()

del s1
