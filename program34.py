"""
    34.Write a program to demonstrate instance 
    methods class methods and static methods. 
"""
class Student:
    college = "Marwadi University"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display(self):
        print("Name:", self.name)

    # Class method
    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    # Static method
    @staticmethod
    def message():
        print("Welcome Students")

s1 = Student("Komal")

s1.display()
Student.show_college()
Student.message()
