"""
    38.Write a program to demonstrate encapsulation 
    and abstraction using classes. 
"""
from abc import ABC, abstractmethod

class Bank(ABC):

    @abstractmethod
    def interest(self):
        pass

class SBI(Bank):
    def interest(self):
        print("Interest Rate: 7%")

class Account:
    def __init__(self):
        self.__balance = 10000

    def show_balance(self):
        print("Balance:", self.__balance)

obj = SBI()
obj.interest()

acc = Account()
acc.show_balance()
