# 3. Inheritance (10 Questions)
# Create a Person class and inherit it in a Student class.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, my name is {self.name} and I am {self.age} years old."

class Student(Person):  
    def study(self):
        return f"{self.name} is currently studying for exams."

s = Student("Amit", 20)
print(s.introduce()) 
print(s.study())      

# Create an Animal class and derive Dog, Cat, and Horse classes with their own methods.
class Animal:
    def eat(self):
        return "This animal is eating food."

class Dog(Animal):
    def bark(self): return "Woof! Woof!"

class Cat(Animal):
    def meow(self): return "Meow!"

class Horse(Animal):
    def gallop(self): return "Neigh! Galloping fast!"


d = Dog()
print(d.eat())  
print(d.bark())  

# Implement single inheritance using Employee and Manager classes.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        return f"{self.name} is writing code and working hard."

class Manager(Employee):
    def hold_meeting(self):
        return f"{self.name} is leading a team synchronization meeting."


mgr = Manager("Rahul", 85000)
print(mgr.work())     
print(mgr.hold_meeting())  

# Implement multilevel inheritance using Vehicle → Car → ElectricCar.
class Vehicle:
    def move(self): return "Moving forward..."

class Car(Vehicle):
    def play_music(self): return "Playing radio tunes in the car."

class ElectricCar(Car):
    def charge_battery(self): return "Plugging in to charge the battery."


tesla = ElectricCar()
print(tesla.move())            
print(tesla.play_music())    
print(tesla.charge_battery())

# Implement hierarchical inheritance using Shape → Circle, Rectangle, and Square.

class Shape:
    def draw(self): return "Drawing a shape on the canvas."

class Circle(Shape):
    def draw_circle(self): return "Drawing a perfectly round circle."

class Rectangle(Shape):
    def draw_rectangle(self): return "Drawing 4 sides with 90-degree corners."

class Square(Shape):
    def draw_square(self): return "Drawing a shape with 4 completely equal sides."

c = Circle()
s = Square()
print(c.draw())         
print(c.draw_circle())
print(s.draw_square())

# Create a BankAccount class and derive SavingsAccount and CurrentAccount.
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def check_balance(self):
        return f"Current Balance: ${self.balance}"

class SavingsAccount(BankAccount):
    def add_interest(self):
        self.balance += self.balance * 0.04
        return f"Interest added! New Balance: ${self.balance}"

class CurrentAccount(BankAccount):
    def check_overdraft(self):
        return "Overdraft facility is fully active on this account."


sa = SavingsAccount(1000)
print(sa.check_balance())
print(sa.add_interest())

# Create a Book class and inherit it into EBook by adding a download feature.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_info(self):
        return f"'{self.title}' written by {self.author}"

class EBook(Book):
    def download(self):
        return f"Downloading '{self.title}' as a PDF layout copy..."

ebook = EBook("Python Basics", "John Doe")
print(ebook.get_info())
print(ebook.download())

# Create a SmartDevice class and inherit SmartPhone and SmartWatch.
class SmartDevice:
    def power_on(self): return "Device booting up... System Online."

class SmartPhone(SmartDevice):
    def make_call(self): return "Dialing phone number..."

class SmartWatch(SmartDevice):
    def track_steps(self): return "Pedometer engine active: 4,500 steps logged."


watch = SmartWatch()
print(watch.power_on())
print(watch.track_steps())  

# Implement multiple inheritance using Camera, Phone, and SmartPhone.
class Camera:
    def take_photo(self): return "Click! High-resolution photo captured."

class Phone:
    def make_call(self): return "Connecting phone line voice call..."

class SmartPhone(Camera, Phone):
    def browse_internet(self): return "Opening web browser tab..."

phone = SmartPhone()
print(phone.take_photo())   
print(phone.make_call())   
print(phone.browse_internet())  


# Create a Teacher class inherited from Person, then create a Professor class inherited from Teacher.

class Person:
    def __init__(self, name):
        self.name = name

    def breathe(self): return f"{self.name} is resting safely."

class Teacher(Person):
    def teach(self): return f"{self.name} is writing code templates on the blackboard."

class Professor(Teacher):
    def publish_research(self): return f"{self.name} published a brand new AI study paper!"

prof = Professor("Dr. Sharma")
print(prof.breathe())        
print(prof.teach())           
print(prof.publish_research())  
