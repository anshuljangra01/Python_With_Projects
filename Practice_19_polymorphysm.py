# 4. Polymorphism (10 Questions)
# Create a Shape class with an area() method and override it in Circle, Rectangle, and Triangle.
class Shape:
    def area(self): 
        return 0

class Circle(Shape):
    def __init__(self, radius): self.radius = radius
    def area(self): 
        return 3.14 * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): 
        return self.w * self.h

class Triangle(Shape):
    def __init__(self, b, h): self.b, self.h = b, h
    def area(self): 
        return 0.5 * self.b * self.h

shapes = [Circle(5), Rectangle(4, 5), Triangle(6, 4)]
for s in shapes: 
    print(s.area())

# Create an Animal class with a sound() method and override it in Dog, Cat, and Lion.
class Animal:
    def sound(self): 
        return "Generic animal noise"

class Dog(Animal):
    def sound(self): 
        return "Woof! Woof!"

class Cat(Animal):
    def sound(self): 
        return "Meow!"

class Lion(Animal):
    def sound(self): 
        return "Roar!"

zoo = [Dog(), Cat(), Lion()]
for animal in zoo: 
    print(animal.sound())

# Implement method overriding using Vehicle and Car classes.
class Vehicle:
    def start(self): 
        return "Vehicle is turning on."

class Car(Vehicle):
    def start(self): 
        return "Car engine purrs to life with a button push!"

my_car = Car()
print(my_car.start())  

# Create a Payment class where different payment methods override the pay() method.
class Payment:
    def pay(self, amount): 
        return f"Processing ${amount}"

class CreditCard(Payment):
    def pay(self, amount):

        return f"Paid ${amount} securely via Credit Card."

class UPI(Payment):
    def pay(self, amount): 
        return f"Paid ${amount} instantly via UPI scan."

p1 = CreditCard()
p2 = UPI()
print(p1.pay(100))
print(p2.pay(50))

# Write a function that accepts different Shape objects and prints their area without checking their type.
def print_any_area(shape_object):
    print("Calculated Area:", shape_object.area())

print_any_area(Circle(10))  
print_any_area(Rectangle(5, 5)) 

# Create a Notification class where Email, SMS, and WhatsApp override the send() method.
class Notification:
    def send(self, msg): 
        pass

class Email(Notification):
    def send(self, msg): 
        
        return f"Email sent: {msg}"

class SMS(Notification):
    def send(self, msg): 
        
        return f"SMS alert sent: {msg}"

class WhatsApp(Notification):
    def send(self, msg): 
        return f"WhatsApp chat pinged: {msg}"


channels = [Email(), SMS(), WhatsApp()]
for channel in channels: print(channel.send("Hello user!"))

# Demonstrate runtime polymorphism using Employee subclasses with different calculate_bonus() implementations.
class Employee:
    def __init__(self, salary): 
        self.salary = salary
    def calculate_bonus(self): 
        return 0

class Intern(Employee):
    def calculate_bonus(self): 
        return 500  

class Developer(Employee):
    def calculate_bonus(self): 
        return self.salary * 0.10  



staff = [Intern(2000), Developer(8000)]
for emp in staff: 
    print("Bonus amount allocated:", emp.calculate_bonus())


# Create a Bird class with a fly() method. Override it in Sparrow and Eagle, and explain how to handle a Penguin that cannot fly.
class Bird:
    def fly(self): 
        return "Flapping wings to soar into the air!"

class Sparrow(Bird):
    pass 

class Eagle(Bird):
    def fly(self): 
        return "Diving rapidly from high mountain peaks!"

class Penguin(Bird):
    def fly(self): 
        return "I cannot fly! Instead, I swim through ocean water."


birds = [Sparrow(), Eagle(), Penguin()]
for b in birds: 
    print(b.fly())


# Implement operator overloading by creating a Vector class that supports the + operator using _add_().
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(2, 4)
v2 = Vector(5, 1)
v3 = v1 + v2  
print(v3)


# Create a list containing different Vehicle objects (Car, Bike, Bus) and call the same move() method on each object to demonstrate polymorphism.
class Car:
    def move(self): 
        return "The car driving smoothly along highway asphalt paths."

class Bike:
    def move(self): 
        return "The bike zipping quickly through narrow gridlock traffic lanes."

class Bus:
    def move(self): 
        return "The bus picking up route commuters at public street side stops."


traffic_fleet = [Car(), Bike(), Bus()]

for vehicle in traffic_fleet: 
    print(vehicle.move())

