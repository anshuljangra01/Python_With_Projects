#  1. Encapsulation (10 Questions)
# Create a BankAccount class with a private __balance attribute. Implement deposit(), withdraw(), and get_balance() methods.
class BankAccount:
    def __init__(self,balance=0):
        self.__balance =balance

    def deposit(self, amount):
        if amount > 0:
          self.__balance +=amount
          return "Depositing Balance....."

    def withdraw(self, amount):
        if amount >0 and amount <=self.__balance:
            self.__balance -=amount
            return "Withdraw Balance ..... "
        else:
            print("Insufficient Balance or invalid amount ")
            return False

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

print(account.get_balance()) 
print(account.deposit(500))        
print(account.get_balance())
print(account.withdraw(1000)) 
print(account.get_balance())


        
# Write a Student class where the student's marks are private. Allow updating marks only if they are between 0 and 100.
class student:
    def __init__(self,marks=00):
        self.__marks =marks

    def get_marks(self):
        return self.__marks

    def set_marks(self,new_marks):
        if  new_marks >= 0 and new_marks<=100:
            self.__marks = new_marks
            return "Marks is updating.... "
        else:
            print("Invalid marks!")    

show = student(50)
print("Your marks are: ",show.get_marks())
print(show.set_marks(87))
print("Your marks are: ",show.get_marks())

  
# Create an Employee class with a private salary attribute. Prevent setting a negative salary.
class employee:
    def __init__(self ,name,salary=0):
        self.__salary =salary
        self.name =name

    def get_salary(self):
        return self.__salary 
       
    def set_salary(self,new_salary):
        if new_salary>=0:
            self.__salary = new_salary
            return "New salary is updating..."
        else:
            print("Some one tries to input a negative number..... ")


emp=employee("Jai",50000)
print("Employee Name: ",emp.name)
print("Salary is : ",emp.get_salary())        

              
        

# Design a Car class with a private fuel level. Implement methods to refill fuel and drive the car while preventing negative fuel.
class car:
    def __init__(self, fuel_level):
        self.__fuel_level =fuel_level

    def get_fule(self):
        return self.__fuel_level    

    def refill(self, amount):
        if amount > 0:
            self.__fuel_level += amount
            return f"Refilled {amount}L. Fule level is now {self.__fuel_level}"
        return "Invalid refill amount ..!.."
     
    def drive(self,fuel_used):
        if fuel_used <=self.__fuel_level and fuel_used  > 0:
            self.__fuel_level -= fuel_used
            return f"Drove the car. Fule left: {self.__fuel_level}L."
        else:
            print("Not enough fuel to drive")

cost =car(30)
print(cost.refill(100))
print(cost.refill(40))
print(cost.drive(120))
               


# Create a Laptop class with a private battery percentage. Allow charging only up to 100%.
class laptop:
    def __init__(self,battery_per):
        self.__battery =battery_per

    def get_battery(self):
        return self.__battery
    
    def charge(self,amount):
        potential_charge = self.__battery + amount
        if potential_charge >100:
            self.__battery =100
            print("laptop is fully charged ....")
        else:
            self.__battery =potential_charge
            print(f"Charging .... Battery is now at {self.__battery}%")

mylaptop = laptop(50)
mylaptop.charge(30)
mylaptop.charge(20)
# mylaptop.charge(2)
                

        

# Implement a ShoppingCart class where the item list is private and can only be modified using add_item() and remove_item() methods.
class shoppingcart:
    def __init__(self):
        self.__items =[]

    def add_item(self,item):
        self.__items.append(item)
        return f"Added {item} to the cart. " 

    def remove_item(self,item):
        if item in self.__items:
            self.__items.remove(item)
            return f"Rmoving {item} from the cart. "
        else:
            return f"Item {item} is not present in the Cart "
    def get_items(self):
        return self.__items               

cart =shoppingcart()
print(cart.add_item("apple"))
print(cart.add_item("soap"))
print(cart.add_item("softDrink"))

print("Items in your cart are:", cart.get_items())

# Test removal
print(cart.remove_item("soap"))
print(cart.remove_item("chocolate")) 

print("Final items in your cart are:", cart.get_items())

# Create a LibraryBook class with a private availability status. Provide methods to issue and return the book.
class LibraryBook:
    def __init__(self, title):
        self.title = title
        self.__is_available = True 

    def issue_book(self):
        if self.__is_available:
            self.__is_available = False
            return f"Success: '{self.title}' has been issued to you."
        else:
            return f"Error: '{self.title}' is already checked out!"

    def return_book(self):
        if not self.__is_available:
            self.__is_available = True
            return f"Success: '{self.title}' has been returned to the library."
        else:
            return f"Error: '{self.title}' was already inside the library!"

book = LibraryBook("Why I Am an Atheist")
book = LibraryBook("Wings of Fire")
book = LibraryBook("Ignited Minds")
print(book.issue_book())   
print(book.issue_book()) 
print(book.return_book()) 

# Write a Patient class where medical records are private. Allow viewing records only through a method.
class Patient:
    def __init__(self, name):
        self.name = name
        self.__medical_records = [] 

    def add_record(self, record):
        self.__medical_records.append(record)

    def view_records(self):
        if len(self.__medical_records) == 0:
            return f"No records found for patient {self.name}."
        return f"Medical History for {self.name}: {self.__medical_records}"


patient1 = Patient("John Doe")
patient1.add_record("Flu vaccination - Jan 2026")
patient1.add_record("Routine physical checkup - May 2026")

print(patient1.view_records()) 

# Create a Wallet class with a private balance using the @property decorator for controlled access.
class Wallet:
    def __init__(self, initial_amount=0):
        self.__balance = initial_amount

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, new_amount):
        if new_amount >= 0:
            self.__balance = new_amount
        else:
            print("Error: Wallet balance cannot drop below zero!")


my_wallet = Wallet(100)

print("Current Balance:", my_wallet.balance) 
my_wallet.balance = 250          
print("New Balance:", my_wallet.balance)

my_wallet.balance = -50                       


# Design an ATM class where the PIN is private and can only be changed after verifying the current PIN.
class ATM:
    def __init__(self, card_holder, initial_pin="1234"):
        self.card_holder = card_holder
        self.__pin = initial_pin  

    def change_pin(self, current_pin, new_pin):
        if current_pin == self.__pin:
            self.__pin = new_pin
            return "Success: Your PIN has been securely updated."
        else:
            return "Security Error: Current PIN verification failed!"

my_atm = ATM("Alice")

print(my_atm.change_pin("0000", "5678"))  
print(my_atm.change_pin("1234", "9999"))  




#  Bonus Challenge (Mixed OOP)
# Design a Library Management System using all four OOP pillars.
# Build a Banking System with different account types.
# Create an Online Shopping System with products, users, and payments.
# Build a Hospital Management System.
# Create a School Management System.
# Design a Food Delivery Application.
# Create a Movie Ticket Booking System.
# Build a Hotel Management System.
# Create a Vehicle Rental System.
# Design a Gym Membership Management System using encapsulation, abstraction, inheritance, and polymorphism together.
# These questions are suitable for intermediate Python learners and are similar in complexity to those commonly asked in coding interviews and OOP practical exams.


#  Design a Library Management System using all four OOP pillars.
# Build a Banking System with different account types.
# Create an Online Shopping System with products, users, and payments.
# Build a Hospital Management System.
# Create a School Management System.
# Design a Food Delivery Application.
# Create a Movie Ticket Booking System.
# Build a Hotel Management System.
# Create a Vehicle Rental System.
# Design a Gym Membership Management System using encapsulation, abstraction, inheritance, and polymorphism together.