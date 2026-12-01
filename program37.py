"""
    37.Write a program to illustrate method resolution 
    order and magic methods. 
"""
class A:
    def show(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(A):
    def show(self):
        print("Class C")

class D(B, C):
    pass

obj = D()

obj.show()

print("MRO:")
print(D.mro())

print("Magic Method:")
print(obj.__class__)
