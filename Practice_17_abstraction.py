from abc import ABC, abstractmethod 
#  2. Abstraction (10 Questions)
# Create an abstract class Vehicle with abstract methods start() and stop(). Implement them in Car and Bike.

# class YourAbstractClass(ABC): # Inherit from ABC
#     @abstractmethod
#     def your_method_name(self):
#         pass

class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class car (vehicle):
    def start(self):
        return "car started: Engine Roars to life, Dashboard Lights up!"
    def stop(self):
        return "Car stopped: Engine turned off, Breaks Applied. "    

class bike(vehicle):
    def start (self):
        return "Bike Started: self start pressed, exhaudts rumbles... "
    def stop(self):
        return "Bike stopped: Hand breaks squeezed, engine cuts out. "
my_car =car()
print(my_car.start())
print(my_car.stop())

my_bike =bike()
print(my_bike.start())
print(my_bike.stop())

# Design an abstract class Employee with an abstract method calculate_salary(). Implement it in FullTimeEmployee and PartTimeEmployee.

# The Blueprint
class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, hours_worked, hourly_rate):
        super().__init__(name)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

emp1 = FullTimeEmployee("Alice", 5000)
emp2 = PartTimeEmployee("Bob", 40, 25)

print(f"{emp1.name}'s Salary: ${emp1.calculate_salary()}")  
print(f"{emp2.name}'s Salary: ${emp2.calculate_salary()}")  


# Create an abstract class Shape with an abstract method area(). Implement it for Rectangle, Circle, and Triangle.

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


rect = Rectangle(10, 5)
circ = Circle(7)
tri = Triangle(6, 8)

print("Rectangle Area:", rect.area()) 
print("Circle Area:", circ.area())   
print("Triangle Area:", tri.area())  


# Create an abstract class Payment with a pay() method. Implement it in CreditCardPayment, UPIPayment, and CashPayment.

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(Payment):
    def pay(self, amount):
        return f"Successfully processed ${amount} via Credit Card."

class UPIPayment(Payment):
    def pay(self, amount):
        return f"Successfully processed ${amount} via UPI QR Code."

class CashPayment(Payment):
    def pay(self, amount):
        return f"Successfully recorded ${amount} paid in Cash."

p1 = CreditCardPayment()
p2 = UPIPayment()
p3 = CashPayment()

print(p1.pay(150))
print(p2.pay(20))
print(p3.pay(100))


# Design an abstract class Appliance with methods turn_on() and turn_off(). Implement them for Fan and AC.
class Appliance(ABC):
    @abstractmethod
    def turn_on(self): pass
    @abstractmethod
    def turn_off(self): pass

class Fan(Appliance):
    def turn_on(self): return "Fan is spinning at high speed."
    def turn_off(self): return "Fan has stopped spinning."

class AC(Appliance):
    def turn_on(self): return "AC is on, cooling set to 22°C."
    def turn_off(self): return "AC is off, vents closing."

my_fan = Fan()
my_ac = AC()
print(my_fan.turn_on())
print(my_ac.turn_on())

# Create an abstract class Animal with abstract methods eat() and sound(). Implement them in Dog, Cat, and Cow.
class Animal(ABC):
    @abstractmethod
    def eat(self): pass
    @abstractmethod
    def sound(self): pass

class Dog(Animal):
    def eat(self): return "Dog is eating crunch kibble."
    def sound(self): return "Dog says: Woof! Woof!"

class Cat(Animal):
    def eat(self): return "Cat is drinking milk."
    def sound(self): return "Cat says: Meow!"

class Cow(Animal):
    def eat(self): return "Cow is chewing green grass."
    def sound(self): return "Cow says: Moo!"

dog = Dog()
cat = Cat()
print(dog.sound())
print(cat.eat())


# Design an abstract class Notification with send_notification(). Implement it for Email, SMS, and PushNotification.
class Notification(ABC):
    @abstractmethod
    def send_notification(self, message): pass

class Email(Notification):
    def send_notification(self, message):
        return f"Sending Email: [Subject: Alert] -> {message}"

class SMS(Notification):
    def send_notification(self, message):
        return f"Sending SMS: -> {message}"

class PushNotification(Notification):
    def send_notification(self, message):
        return f"Sending Phone Push Alert: -> {message}"

notifier = SMS()
print(notifier.send_notification("Your OTP code is 4821."))

# Create an abstract class Database with methods connect() and disconnect(). Implement them for MySQL and MongoDB.

class Database(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def disconnect(self): pass

class MySQL(Database):
    def connect(self): return "Connected to MySQL relational tables."
    def disconnect(self): return "MySQL connection closed safely."

class MongoDB(Database):
    def connect(self): return "Connected to MongoDB NoSQL JSON database."
    def disconnect(self): return "MongoDB connection closed safely."


db = MongoDB()
print(db.connect())
print(db.disconnect())


# Create an abstract class GameCharacter with an abstract method attack(). Implement it in Warrior, Mage, and Archer.

class GameCharacter(ABC):
    @abstractmethod
    def attack(self): pass

class Warrior(GameCharacter):
    def attack(self): return "Warrior swings a massive heavy sword!"

class Mage(GameCharacter):
    def attack(self): return "Mage casts a destructive firebolt spell!"

class Archer(GameCharacter):
    def attack(self): return "Archer shoots a piercing longbow arrow!"

hero1 = Warrior()
hero2 = Mage()
print(hero1.attack())
print(hero2.attack())

# Design an abstract class FileHandler with read() and write() methods. Implement them for TextFile and CSVFile.
from abc import ABC, abstractmethod

class FileHandler(ABC):
    @abstractmethod
    def read(self): pass
    @abstractmethod
    def write(self, data): pass

class TextFile(FileHandler):
    def read(self): return "Reading plain text lines..."
    def write(self, data): return f"Writing text string data: '{data}'"

class CSVFile(FileHandler):
    def read(self): return "Reading structured comma-separated rows..."
    def write(self, data): return f"Writing rows to tabular columns: '{data}'"

handler = CSVFile()
print(handler.read())
print(handler.write("Name, Age, Salary"))


