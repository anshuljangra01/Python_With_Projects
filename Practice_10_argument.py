import math
#  1. Write a function using *args to return the sum of all numbers passed.
# def my_fun(*args):
        
#         print("The sum of total numbers is :",args)
# my_fun(12+23+34+56)

# 2. Write a function that accepts *args and returns the largest number.
# def my_fun(*args):
        
#         print("The maximum numbers is :",max(args))
# my_fun(12,23,34,56)
# 3. Count how many even and odd numbers are passed using *args.
# def even_odd(*args):
#     odd_count=0
#     even_count=0
#     for arg in args:
#         if arg % 2 ==0:
#             even_count+=1   
#         else:
#             odd_count+=1 
#     return even_count,odd_count        
            
# even,odd=even_odd(12,23,45,56,67,56)
# print("Even number count is :",even)
# print("odd number count is :",odd)
               
# 4. Write a function that returns the average of all values passed through *args.
# def average(*args):
#     Total_sum =0
#     for arg in args:
#        Total_sum= Total_sum+arg
#     return Total_sum /len(args)

# result =average(12,13,14,15,16)
# print("Average number is :",result)


# 5. Accept multiple strings using *args and print only those with more than 5 characters.
# def string(*args):
#     for arg in args: 
#         if len(arg) >=5:
#             print ("The string is :",arg)
#         else:
#             print(f"String {arg} is too short to print")

# string("Anshul","Sameer","Aman")

# 6. Create a function that multiplies all numbers passed through *args.
# def product(*args):
#     multiply=1
#     for arg in args:
#          multiply=multiply* arg
#     return multiply
# result =product(1,2,3,4,5,6,10)
# print("The multiplication is:",result)  
#   
# 7. Write a function using *args that prints each element with its index.
# def index(*args):
#      for i,ele in enumerate(args):
#           print(f"The index is {i} and element is {ele}")
# index(12,13,14,15,16)         

# 8. Accept mixed data types using *args and count integers, floats, and strings separately.
# def mix(*args):
#     intcount=0
#     floatcount=0
#     stringcount=0
#     for arg in args:
#         if type(arg) is int:
#             intcount+=1
#         elif type(arg) is float:
#              floatcount+=1
#         elif type(arg) is str:
#              stringcount+=1  

#     print(f"Integers: {intcount}")
#     print(f"Floats: {floatcount}")
#     print(f"Strings: {stringcount}")

# mix(12, "Anshul", 3.14, "Sameer", 45, 0.5, "Aman")

# 9. Write a function that removes duplicate values from *args and returns a list.
# def remove_duplicate(*args):
#     unique_list = []
    
#     for arg in args:
#         if arg not in unique_list:
#             unique_list.append(arg)
            
#     print("Unique elements:", unique_list)
    
# remove_duplicate(1, 2, 3, 2, 4, 3)

# 10. Accept *args and print only numbers divisible by both 3 and 5.
# def div(*args):
#      for arg in args:
#         if arg/3 ==0 and arg/5 ==0:
#             print(f"{arg} is divisible by both 3 and 5 ")
#         else:
#             print(f"{arg} is not divisible by 3 and 5 ")
# div(15,12,30)  

# ⸻

# **kwargs (10 Questions)

# # 11. Write a function using **kwargs to display all key-value pairs.
# def info(**kwargs):
    
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# info(name="Rajeev", age=22, city="Kurukshetra", role="Python_Developer")

# 12. Create a student profile function using **kwargs that prints Name, Age, Course, and City.
# def info(**kwarg):
#     name= kwarg.get('name')
#     age= kwarg.get('age')
#     course= kwarg.get('course')
#     city= kwarg.get('city')

#     print("name",name)
#     print("age",age)
#     print("course",course)
#     print("city",city)
# info(name="Rahul", age=21, course="Computer Science", city="Delhi")    

# 13. Count how many keyword arguments are passed to a function.
# def count(**kwargs):
#     Total_count=len(kwargs)
#     print(f"Total keyword arguments passed: {Total_count}")
# count(a=1, b=2, c=3, d=4, e=5)

# 14. Write a function that prints only integer values from **kwargs.
# def integer(**kwargs):
#     for val in kwargs.values():
#         if type(val) is int:
#             print(f"The integer value is: {val}")
#         else:
#             print(f"This is not an integer value: {val}")  
# integer(a=1,b=2,c=3,d="Jai")          

# 15. Find the keyword whose value is the longest string.
# def string(**kwargs):
#     longest=" "
#     for val in kwargs.values():
#         if len(val) > len(longest):
#             longest = val

#     if longest:
#         print("The longest string is :", longest)
#     else:
#         print("No string is passed")
# string(state="Hayrana",city2="Rohtak",city1="Jind")  

# 16. Write a function using **kwargs that checks whether "salary" exists and prints a bonus if salary > 50000.

# def check_bonus(**kwargs):
   
#     if 'salary' in kwargs:
#         salary = kwargs['salary']
#         if salary > 50000:
#             bonus = salary * 0.10 
#             print(f"Salary is {salary}. Eligible for a bonus of: {bonus}")
#         else:
#             print(f"Salary is {salary}. Not eligible for a bonus (must be over 50000).")
            
#     else:
#         print("The 'salary' keyword argument was not provided.")

# check_bonus(name="Amit", salary=60000, role="Manager")

# 17. Accept employee details using **kwargs and print only keys whose values are strings.
# def integer(**kwargs):
#     for keys,val in kwargs.items():
#         if type(val) is str:
#             print(f"The key is: {keys}")
#         else:
#             print(f"The key is not present in string form")  
# integer(a=1,b=2,c=3,name="Jai")

# 18. Merge two dictionaries and pass them to a function using **kwargs.

# def my_function(**kwargs):
#      for key, value in kwargs.items():
#         print(f"Key: {key}, Value: {value}")

# dict1 = {'a': 1, 'b': 2}
# dict2 = {'c': 3, 'd': 4}
# merge_dict= dict1 | dict2

# print(merge_dict)
# my_function(**merge_dict)


# 19. Write a function that calculates the total of all numeric values in **kwargs.

def total_values(**kwargs):
    total = 0
    
    for value in kwargs.values():
        if isinstance(value, (int, float)):
            total += value
            
    print(f"The total sum of numeric values is: {total}")

total_values(price=100, tax=5.5, discount=10, item_name="Shoes")

# 20. Print all keyword arguments in alphabetical order of their keys.

def print_kwargs(**kwargs):
    for key in sorted(kwargs):
        print(f"{key}: {kwargs[key]}")

print_kwargs(zebra="Stripes", monkey="Banana", apple="Fruit", cat="Meow")

# ⸻

# Scope + Functions + Loops + Conditions (10 Questions)

# 21. Create a global variable count. Write a function that increases it by 1 using the global keyword.

count = 0  # Global variable
def increment():
    global count  
    count += 1

increment()
print(count) 

# 22. Write a function with a local variable and show that it cannot be accessed outside the function.
def my_function():
    local_var = "I am local"
    print(local_var)  # Works inside the function

my_function()
#  cause a NameError and local_var not defined
# print(local_var)

# 23. Create nested functions where the inner function modifies the outer variable using nonlocal.

# def outer_function():
#     x = 10  

#     def inner_function():
#         nonlocal x
#         x = 20
#     inner_function()
#     print(x) 

# outer_function()

# 24. Write a function that counts vowels in a string using a loop and conditions.
def vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1
    return count
print(vowels("Hello World"))

# 25. Write a function that returns the factorial of a number using a loop.
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result
print(factorial(5))

# 26. Write a function that checks whether a given number is prime.
def prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False  
    return True

print(prime(11)) 

# 27. Write a function that prints the Fibonacci series up to n terms.
def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    
fibonacci(5) 
print()
# 28. Create a function that accepts a list and returns only numbers greater than the average of the list.
def average(numbers):
  
    total = sum(numbers)
    average = total / len(numbers)
    result = []

    for num in numbers:
        if num > average:
            result.append(num)
    return result

print(average([10, 20, 30, 40]))  
# 29. Write a function that accepts a
#  list of integers and returns a dictionary with counts of even and odd numbers.

def even_odd(numbers):
    counts = {"even": 0, "odd": 0}

    for num in numbers:
        if num % 2 == 0:
            counts["even"] += 1
        else:
            counts["odd"] += 1
    return counts

print(even_odd([1, 2, 3, 4, 5]))  

# 30. Write a function that accepts a list using *args and **kwargs, where **kwargs contains "operation" ("sum", "max", or "min"). Perform the requested operation using loops and conditions.
def operation(*args, **kwargs):
    if not args:
        return None

    operation = kwargs.get("operation")

    if operation == "sum":
        total = 0
        for num in args:
            total += num
        return total
    elif operation == "max":
        highest = args[0]
        for num in args:
            if num > highest:
                highest = num
        return highest
    elif operation == "min":
        lowest = args[0]
        for num in args:
            if num < lowest:
                lowest = num
        return lowest
    else:
        return "Invalid operation"

print(operation(5, 10, 2, 8, operation="sum"))  
print(operation(5, 10, 2, 8, operation="max"))  
