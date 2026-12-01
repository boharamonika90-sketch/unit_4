"""
    33.Write a program to illustrate instance variables
    and class variables.
"""
class Student:
    college = "Marwadi University"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("College:", Student.college)

s1 = Student("Komal", 22)
s2 = Student("Payal", 21)

s1.display()
s2.display()
