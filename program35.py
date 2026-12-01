"""
    35.Write a program to implement single multilevel 
    and multiple inheritance. 
"""
# Single inheritance
class A:
    def show(self):
        print("Class A")

class B(A):
    def display(self):
        print("Class B")

obj = B()
obj.show()
obj.display()


# Multilevel inheritance
class C:
    def show_c(self):
        print("Class C")

class D(C):
    def show_d(self):
        print("Class D")

class E(D):
    def show_e(self):
        print("Class E")

obj = E()
obj.show_c()
obj.show_d()
obj.show_e()


# Multiple inheritance
class Father:
    def father(self):
        print("Father Class")

class Mother:
    def mother(self):
        print("Mother Class")

class Child(Father, Mother):
    pass

obj = Child()
obj.father()
obj.mother()
