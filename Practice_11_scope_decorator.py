import time
# Scope Questions (1–15)

# Write a function that uses a global variable to keep track of the total number of even numbers entered by the user.
# count =0
# def even(*args):
#     global count 
#     for arg in args:
#         if arg%2 ==0 :
#             count+=1
#     return count
# print(f"The even count is : {even(1,2,3,4,6,8,9)}")

# Create a nested function where the inner function updates the outer variable using nonlocal after checking a condition.
# def outer():
#     numb=5
#     def inner(x):
#         nonlocal numb
#         if x> numb:
#             numb=x
#     inner(12)
#     print("Updates value is :",numb)
# outer()


# Write a function that returns another function (closure) which multiplies every number in a loop by a remembered value.

# def outer(number):
#     def multiplier(numbers_list):
#         result = []
#         for num in numbers_list:
#             result.append(num * number)  
#         return result
#     return multiplier

# triple = outer(3)
# print(triple([1, 2, 3, 4]))


# Create a program showing the difference between local and global variables using conditions.
# value = "I am global"
# def variable(condition):
#     if condition:
#         value = "I am local" 
#         print("Inside function (local):", value)

# variable(True)
# print("Outside function (global):", value )

# Write a function that counts vowels in multiple strings using a nested function and nonlocal.
# def outer1(string):
#     count =0
#     vowels="aeiouAEIOU"
#     def vowel(character):
#         nonlocal count
#         for char in character:
#             if char in vowels:
#                 count+=1
#     for text in string:
#         vowel(text)
#     return count

# words = ["hello", "world", "python"]
# print(outer1(words))      

    

# Create a function that returns three inner functions (add, subtract, multiply) sharing the same outer variable.
# def cal(num1, num2):
    
#     def add(n1, n2):
#         return n1 + n2
    
#     def difference(n1, n2):
#         return n1 - n2

#     def product(n1, n2):
#         return n1 * n2
    
#     final_add = add(num1, num2)
#     final_sub = difference(num1, num2)
#     final_prod = product(num1, num2)
#     return final_add, final_sub, final_prod

# sum_, sub, prod = cal(1, 2)

# print(f"Addition: {sum_}, Subtraction: {sub}, Multiplication: {prod}")
        

# Write a function that updates a global list only if an element is not already present.
# update = [1,2,3,4,5,6]
# print(update)
# def element(*args):
#     for num in args:
#         if num not in update:
#             update.append(num)
#             print("Update successfull.....")
#         else:
#             print("Already present ....")  
#     print(update)          
# element(7,8,1)

# Create a nested function that calculates the factorial of a number using a loop while modifying an outer variable.
# def cal_fact(n):
#     result =1
#     def fact():
#         nonlocal result
#         for i in range (n,0,-1):
#             result *= i
#     fact()
#     return result

# print("Factorial is :",cal_fact(5))

# Write a closure that remembers a discount percentage and applies it to multiple prices.
# def discounter(percent):

#     def apply(price):
#         return price * (1 - percent / 100)
#     return apply

# twenty_off = discounter(20)
# print(twenty_off(100))  
# print(twenty_off(50))   


# Create a function where a local variable shadows a global variable. Predict and verify the output.

# x = "Global"
# def demo():
#     x = "Local"
#     print("Inside function:", x)

# demo()
# print("Outside function:", x)

# Write a nested function that counts positive and negative numbers using nonlocal.
# def signs(numbers_list):
#     pos_count = 0
#     neg_count = 0
    
#     def check_numbers():
#         nonlocal pos_count, neg_count
#         for num in numbers_list:
#             if num > 0:
#                 pos_count += 1
#             elif num < 0:
#                 neg_count += 1
                
#     check_numbers()
#     return f"Positives: {pos_count}, Negatives: {neg_count}"

# print(signs([1, -2, 3, -4, 5])) 

# # Create a closure that remembers a password and checks multiple user inputs.
# def set_password(correct_password):
#     def check_input(attempt):
#         return attempt == correct_password
#     return check_input

# verify = set_password("secret123")
# print("Access Status:...",verify("wrong_pass"))  
# print("Access stauts:...",verify("secret123"))   


# Write a program using nested functions where the inner function modifies a counter every time it's called.
# def counter():
#     count = 0
    
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment
# my_counter = counter()
# print(my_counter())  
# print(my_counter())  

# Write a closure that remembers an operator (+, -, *, /) and performs calculations on different inputs.
# def calculator(operator):
    
#     def calculate(a, b):
#         if operator == "+": return a + b
#         if operator == "-": return a - b
#         if operator == "*": return a * b
#         if operator == "/": return a / b
#     return calculate


# multiplier = calculator("*")
# print(multiplier(4, 5)) 

# Create a nested function that accepts *args, counts even numbers, and stores the result using nonlocal.
# def even_counter(*args):
#     even_count = 0
    
#     def find_evens():
#         nonlocal even_count
        
#         for num in args:
#             if num % 2 == 0:
#                 even_count += 1
                
#     find_evens()
#     return even_count

# print(even_counter(1, 2, 3, 4, 5, 6))  


# Decorator Questions (16–30)


# Write a decorator that prints "Function Started" before execution and "Function Ended" after execution.
# def function_log(func):
#     def warpper(*arg,**kwargs):
#         print("Function started")

#         result =func(*arg,**kwargs)

#         print("Function Ended")
#         return result
#     return warpper

# @function_log
# def hello(name):
#     print(f"hello {name}!")
# hello("Aditya")

# Create a decorator that counts how many times the decorated function has been called.
# def count_fun(func):
#     count =0
#     def counter(*args,**kwargs):
#         nonlocal count
#         count+=1
#         print(f" {func.__name__} has been called {count} times")
#         return func(*args,**kwargs)
#     return counter
# @count_fun
# def greet():
#     print("Hi")

# greet()    
# greet()    
# greet()  

# Write a decorator that allows the function to execute only if the first argument is greater than 0.
# def only(func):
#     def Greater_than(*args,**kwargs):
#         if args and args[0]>0:
#             return func(*args,**kwargs)
#         else: 
#             print("Execution Terminated: The first argument is Zero 0 ")
#             return None
#     return Greater_than

# @only 
# def number(*args):
#     print(f"Function running arguments: {args}")

# number(1,2,3,4,5,0)
# number(0,2,3,4,5,0)

# Create a decorator that prints all *args before calling the function.
# def decorator(func):
#     def Wrapper(*args):
#         print(f"Arguments passed to function: {args}")
#         return func(*args)    
#     return Wrapper

# @decorator
# def my_fun(*args):
#     print("Function calling:",{args})
# my_fun(1,2,3,4,5)    


# Write a decorator that prints all **kwargs before calling the function.
# def decorator(func):
#     def Wrapper(**kwargs):
#         print(f"Arguments passed to function: {kwargs}")
#         return func(**kwargs)    
#     return Wrapper

# @decorator
# def my_fun(**kwargs):
#     print("Function calling:",kwargs)

# my_fun(Name="Aman",course="Data Analyst")

# Create a decorator that checks whether all numbers passed through *args are positive before executing the function.
# def _positive(func):
#     def wrapper(*args, **kwargs):
       
#         if all(num > 0 for num in args):
#             return func(*args, **kwargs)
#         else:
#             print("Execution stopped: Not all numbers are positive.")
#             return None
#     return wrapper

# @_positive
# def multiply_all(*args):
#     print("Function executed successfully!")

# multiply_all(1, 2, 3, 4)  
# multiply_all(1, -2, 3, 4)

# Write a decorator that checks if a keyword argument is_admin=True exists before executing the function.
# def is_admin(func):
#     def wrapper(**kwargs):
#         if kwargs.get("is_admin"):
#             print("Access Granted.....")
#             return func(**kwargs)
#         else:
#             print("Access Denied....!")
#             return None
#     return wrapper

# @is_admin
# def evaluate(**kwargs):
#     print ("Function argumets:",kwargs)

# evaluate(password ="is_admin")
# # evaluate(is_admin=True)
# evaluate(username="Aman", is_admin=True) 

# Create a decorator that repeats a function 5 times using a loop.
# def loop(func):
#     def wrapper(*args,**kwargs):
#         for i in range(5):
#             func(*args,**kwargs)
#     return wrapper

# @loop 
# def call():
#     print("The function is Calling:")

# call()


# Write a decorator that prints the returned result only if it is an even number.
def this(func):
    def warpper(*args,**kwargs):
        result =(func(*args,**kwargs))
        if result % 2 ==0:
            print("The result is :",result)
        else:
            return None
        return result
    return warpper

@this
def add_numbers(a, b):
    return a + b        
add_numbers(4, 2)

# Create a decorator that converts the returned string to uppercase.
def Upper_function(func):
    def wrapper(*args,**kwargs):
        String =func(*args,**kwargs)
        upper_string =String.upper()
        return upper_string
    return wrapper

@Upper_function
def my_fun(name):
    return f"Your name is: {name}"

result =my_fun("Aditya")
print(result)

# Write a decorator that measures the execution time of a function.
print()
def measure(func):
    def wrapper(*args,**kwargs):
        start_time=time.time()
        result =func(*args,**kwargs)
        end_time= time.time()
        ex_time =end_time - start_time
        print(f"The execution Time: {ex_time:.6f} seconds")
        return result
    return wrapper     

@measure
def calculate_time(*args,**kwargs):
    return "Function task completed"
output = calculate_time()

# Create two decorators:
# First decorator prints "Before Execution".
# Second decorator prints "After Execution".
# Apply both to the same function.
print()
def before(func):
    def wrapper(*args,**kwargs):
        print("Before Execution")
        return  func(*args,**kwargs)
    return(wrapper)

def after(func):
    def wrapper(*args,**kwargs):
        result =func(*args,**kwargs)
        print("After Executoin")
        return result
    return wrapper
    
@before
@after
def my_fun():
    return "code is running..... "

output =my_fun()
print(output)

# Write a decorator that logs the function name, *args, and **kwargs every time the function is called.
print()
def logs(func):
    def wrapper(*args,**kwargs):
        print(f"Runnung function: {func.__name__} with args= {args} and kwargs= {kwargs}")
        result =func(*args,**kwargs)
        return result
    return wrapper

@logs
def my_func(a,b,greet):
    return f"{greet} The logs are loading...."
output = my_func(10,20,greet="Hi!")
print(output)

# Create a parameterized decorator that repeats a function n times, where n is passed to the decorator.
def repeat(n):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for i in range(n):
                result =func(*args,**kwargs)
                print("The reslut is :",result)
            return result
        return wrapper
    return  decorator 

@repeat(3)
def fun():
    return "Parameterized decorator "

output =fun()
print(output)     

# Build a mini project using decorators where:
# One decorator checks authentication (is_logged_in=True).
# One decorator logs the function call.
# The function accepts *args and **kwargs.
# Use loops, conditions, and operators inside the function to process the data.
