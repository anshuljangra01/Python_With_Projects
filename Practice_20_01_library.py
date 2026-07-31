from abc import ABC , abstractmethod

#  Bonus Challenge (Mixed OOP)
# These questions are suitable for intermediate Python learners and are similar in complexity to those commonly asked in coding interviews and OOP practical exams.

# Design a Library Management System using all four OOP pillars.

class LibraryItem(ABC):
    def __init__(self, title): 
        self.title, self.__borrowed = title, False # Encapsulation
    def check(self): 
        return self.__borrowed
    def toggle(self, state):
        self.__borrowed = state
    @abstractmethod
    def show(self): 
        pass # Abstraction

class Book(LibraryItem): # Inheritance
    def show(self): 
        return f"Book: {self.title}" # Polymorphism

class Magazine(LibraryItem): # Inheritance
    def show(self): 
        return f"Mag: {self.title}" # Polymorphism

class Library:
    def __init__(self): 
        self.__catalog = [] # Encapsulation

    def add(self, item): 
        self.__catalog.append(item) 
        print(f"+ {item.title}")
    def list(self): 
        [print(f"{i.show()} | {'Out' if i.check() else 'In'}") 
         for i in self.__catalog]
    
    def action(self, title, borrow=True):
        for i in self.__catalog:
            if i.title == title and i.check() != borrow:
                i.toggle(borrow); 
                return f"Success: {title}"
        return f"Fail: {title}"

lib = Library()
b1, m1 = Book("The Hobbit"), Magazine("Time")

lib.add(b1)
lib.add(m1)
lib.list()

print(lib.action("The Hobbit", borrow=True))  # Borrow
print(lib.action("The Hobbit", borrow=False)) # Return


# Build a Banking System with different account types.


# Design a Library Management System using all four OOP pillars.


# ***********Create an Online Shopping System with products, users, and payments.


class Payment(ABC): # Abstraction
    @abstractmethod
    def process(self, amount): pass

class CardPayment(Payment): # Inheritance
    def process(self, amount): return f"Paid ${amount} via Credit Card." # Polymorphism

class UPIPayment(Payment): # Inheritance
    def process(self, amount): return f"Paid ${amount} via UPI QR Code." # Polymorphism

class Cart:
    def __init__(self): self.__items = [] # Encapsulation

    def add(self, item, price): self.__items.append((item, price))
    
    def checkout(self, payment_method):
        total = sum(price for item, price in self.__items)
        return payment_method.process(total)

my_cart = Cart()
my_cart.add("Laptop", 1200)
print(my_cart.checkout(UPIPayment()))

#---------------- Build a Hospital Management System.

class Person(ABC): # Abstraction
    def __init__(self, name): self._name = name # Encapsulation
    @abstractmethod
    def get_role(self): pass

class Doctor(Person): # Inheritance
    def get_role(self): return f"Doctor {self._name}: Prescribes medicine." # Polymorphism

class Patient(Person): # Inheritance
    def get_role(self): return f"Patient {self._name}: Receives treatment." # Polymorphism

hospital_people = [Doctor("Dr. Smith"), Patient("John Doe")]
for person in hospital_people:
    print(person.get_role())

# -----------Create a School Management System.


class SchoolMember(ABC): # Abstraction
    def __init__(self, name): self.__name = name # Encapsulation
    def get_name(self): return self.__name
    @abstractmethod
    def perform_duty(self): pass

class Teacher(SchoolMember): # Inheritance
    def perform_duty(self): return f"{self.get_name()} is teaching a lesson." # Polymorphism

class Student(SchoolMember): # Inheritance
    def perform_duty(self): return f"{self.get_name()} is learning and taking notes." # Polymorphism


school = [Teacher("Mr. Davis"), Student("Emily")]
for member in school:
    print(member.perform_duty())


# ------------------Design a Food Delivery Application.

class Order(ABC): # Abstraction
    def __init__(self, food_item, price):
        self.food_item = food_item
        self.__price = price # Encapsulation
    def get_price(self): return self.__price
    @abstractmethod
    def delivery_type(self): pass

class RegularDelivery(Order): # Inheritance
    def delivery_type(self): return f"Delivering {self.food_item} via standard bike route. Total: ${self.get_price() + 3}" # Polymorphism

class ExpressDelivery(Order): # Inheritance
    def delivery_type(self): return f"Delivering {self.food_item} via priority drone fleet. Total: ${self.get_price() + 8}" # Polymorphism

# --- Test ---
orders = [RegularDelivery("Pizza", 15), ExpressDelivery("Sushi", 30)]
for o in orders: print(o.delivery_type())


#-------------- Create a Movie Ticket Booking System.

class Ticket(ABC): # Abstraction
    def __init__(self, movie, base_price):
        self.movie = movie
        self.__price = base_price # Encapsulation
    def _get_base(self): return self.__price
    @abstractmethod
    def calculate_ticket(self): pass

class StandardTicket(Ticket): # Inheritance
    def calculate_ticket(self): return f"{self.movie} Standard Seat Cost: ${self._get_base()}" # Polymorphism

class VIPTicket(Ticket): # Inheritance
    def calculate_ticket(self): return f"{self.movie} VIP Recliner (Includes Snacks) Cost: ${self._get_base() + 10}" # Polymorphism

booking_list = [StandardTicket("Avatar", 12), VIPTicket("Avatar", 12)]
for ticket in booking_list: print(ticket.calculate_ticket())


# ----------------Build a Hotel Management System.

class Room(ABC): # Abstraction
    def __init__(self, room_num):
        self.room_num = room_num
        self.__is_booked = False # Encapsulation
    def check_booked(self): return self.__is_booked
    def book(self): self.__is_booked = True
    @abstractmethod
    def get_features(self): pass

class StandardRoom(Room): # Inheritance
    def get_features(self): return f"Room {self.room_num}: Single Bed & Wi-Fi." # Polymorphism

class SuiteRoom(Room): # Inheritance
    def get_features(self): return f"Room {self.room_num}: King Bed, Jacuzzi & Mini Bar." # Polymorphism

hotel = [StandardRoom(101), SuiteRoom(505)]
for room in hotel:
    room.book()
    print(room.get_features(), f"Booked Status: {room.check_booked()}")


# -----------------------Create a Vehicle Rental System.

class Vehicle(ABC): # Abstraction
    def __init__(self, model, daily_rate):
        self.model = model
        self.__rate = daily_rate # Encapsulation
    def _get_rate(self): return self.__rate
    @abstractmethod
    def calculate_rent(self, days): pass

class RentalCar(Vehicle): # Inheritance
    def calculate_rent(self, days): return f"Car {self.model} Rental for {days} days: ${self._get_rate() * days}" # Polymorphism

class RentalBike(Vehicle): # Inheritance
    def calculate_rent(self, days): return f"Bike {self.model} Rental for {days} days: ${(self._get_rate() * days) * 0.9}" # Polymorphism

fleet = [RentalCar("Sedan", 50), RentalBike("Sport Bike", 20)]
for vehicle in fleet: print(vehicle.calculate_rent(3))


# Design a Gym Membership Management System using encapsulation, abstraction, inheritance, and polymorphism together.

class Membership(ABC): # 1. ABSTRACTION 
    def __init__(self, member_name, base_fee):
        self.name = member_name
        self.__fee = base_fee # 2. ENCAPSULATION 

    def _get_fee(self): 
        return self.__fee 

    @abstractmethod
    def get_perks(self): pass

class BasicMember(Membership): # 3. INHERITANCE 
    def get_perks(self): # 4. POLYMORPHISM
        return f"Member: {self.name} | Tier: Basic | Access: Gym Floor Only | Cost: ${self._get_fee()}"

class PremiumMember(Membership): 
    def get_perks(self): # 4. POLYMORPHISM
        total_cost = self._get_fee() + 20
        return f"Member: {self.name} | Tier: Premium | Access: Gym + Pool + Sauna | Cost: ${total_cost}"

gym_database = [BasicMember("Alice", 30), PremiumMember("Bob", 30)]

print("--- Gym Membership Logs ---")
for member in gym_database:
    print(member.get_perks()) 


