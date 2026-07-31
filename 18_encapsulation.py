# public 
class stu:
    def __init__(self,name,age):
        self.name =name
        self.age=age

s=stu("anshu",21)

print(s.name)
print(s.age)

s.age =21
print(s.age)

# protected

class stu:
    def __init__(self,name,age):
        self._name =name
        self.age=age

s=stu("anshu",21)

print(s._name)
# private

class bank:
    def __init__(self,bal):
        self.__bal =bal
    def show_bal(self):
        return self.__bal
account = bank(5000)

print(account.show_bal())


# getter and setter method

class Bank:
    def __init__(self,balance):
        self.__balance= balance

    def  get_balance(self):
        return self.__balance
    def set_balance(self,amount):
        if amount >=0:
            self.__balance =amount
        else:
            print("Invalid Balance")
account = Bank(1000)
print(account.get_balance())

account.set_balance(2000)
print(account.get_balance())

account.set_balance(-500)        



# ---------------------- Abstraction -----------------

from abc import ABC , abstractmethod

class animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class dog(animal):
    def sound(self):
        return 'Bark'

class cat(animal):
    def sound(self):
        return 'meow'

d= dog()
c =cat()
print(d.sound())        
print(c.sound())        