import math
# Function Arguments and Parameters Practice Questions

# Write a function add(a, b) that returns the sum of two numbers.
def sum(a,b):
    return a+b

result= sum(4,7)
print("Sum of two numbers is: ",result)

# Write a function subtract(a, b) that returns the difference of two numbers.
def sub(a,b):
    return a-b
result= sub(4,7)
print("Difference of two numbers is: ",result)

# Create a function multiply(a, b) that returns the product of two numbers.
def multiply(a,b):
    return a*b
result= multiply(4,7)
print("Product of two numbers is: ",result)
# Write a function divide(a, b) that returns the quotient. Handle division by zero.
def div(a,b):
    return a/b
result= div(4,7)
print("quotient  is: ",result)

# Write a function square(num) that returns the square of a number.
def square(num):
    return num*num
result = square(16)
print (f"The square of number is: {result}")

# Create a function cube(num) that returns the cube of a number.
def cube(num):
    return num*num*num
result = cube(8)
print (f"The cube of number is: {result}")

# Write a function maximum(a, b) that returns the larger of two numbers.

def min_max(num1,num2):
    if num1> num2:
        print(f"{num1} is larger of two numbers")
    elif num1 <num2:
        print(f"{num2} is larger of two numbers")
    else:
        print("Enter two valid numbers: ")
min_max(123,456)       

# Write a function minimum(a, b) that returns the smaller of two numbers.
def min_max(num1,num2):
    if num1> num2:
        print(f"{num2} is smaller of two numbers")
    elif num1 <num2:
        print(f"{num1} is smaller of two numbers")
    else:
        print("Enter two valid numbers: ")
min_max(123,456)

# Create a function is_even(num) that returns True if the number is even; otherwise False.
def is_even(num):
    if num%2 ==0 :
        print(True)
    else:
        print(False)
is_even(45)

    

# Write a function is_prime(num) that returns whether a number is prime.

def is_prime_basic(n):
    if n <= 1:
        return False
  
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


# Create a function factorial(n) that calculates the factorial using a loop.
# fact = 5 = 5*4*3*2*1

# for positive numbers only
 
def fact(n):
    if n<1 or n==0:
        n=1
        return 1
    factorial=1
    for i in range(1,n+1):
      factorial= factorial*i
    print(factorial)
fact(5)            

# Write a function power(base, exponent) that returns base raised to the given exponent.
def power(n,m):
    x=pow(n,m)
    print("answer is :",x)
power(2,3)

# Create a function swap(a, b) that returns the values in swapped order.
def swap(n1,n2):
    print(f" Before swapped numbers are {n1} , {n2}")
    n1,n2 =n2,n1
    print(f" Swapped numbers are: {n1},{n2}")
swap(4,7)  

# Write a function largest_of_three(a, b, c) that returns the largest of three numbers.
# def largest():
#     n1=int(input("Enter a number: "))
#     n2=int(input("Enter second number: "))
#     n3=int(input("Enter third number: "))
#     if n1>n2 and n1>n3:
#         return n1
#     elif n2>n1 and n2>n3:
#         return n2
#     else:
#         return n3
# print("The largest of three numbers is: ",largest())    
    

# Write a function smallest_of_three(a, b, c) that returns the smallest of three numbers.
# def smallest():
#     n1=int(input("Enter a number: "))
#     n2=int(input("Enter second number: "))
#     n3=int(input("Enter third number: "))
#     if n1<n2 and n1<n3:
#         return n1
#     elif n2<n1 and n2<n3:
#         return n2
#     else:
#         return n3
# print("The smallest of three numbers is: ",smallest())

# Create a function average(a, b, c) that returns the average of three numbers.
# def average():
#     n1=int(input("Enter a number: "))
#     n2=int(input("Enter second number: "))
#     n3=int(input("Enter third number: "))
#     avg= (n1+n2+n3)/3
#     return avg
# print("The average of three numbers is: ",average())

# Write a function simple_interest(p, r, t) that calculates simple interest.
#  si = (p * r * t) / 100
# def si():
#     p=float(input("Enter Principle :"))
#     r=float(input("Enter Rate of Interest (Percentage) :"))
#     t=float(input("Enter Time in (Years) :"))
#     return (p * r * t) / 100
# print("The Simple Interest is: ",si())

# Create a function area_rectangle(length, width) that returns the area of a rectangle.

# def area_rectangle():
#     l=int(input("Enter the length: "))
#     w=int(input("Enter the width: "))
#     return l*w
# print("Area of rectangle is :",area_rectangle())

# Write a function perimeter_rectangle(length, width) that returns the perimeter of a rectangle.
# def perimeter_rect():
#     l=int(input("Enter the length: "))
#     w=int(input("Enter the width: "))
#     return 2*(l+w)
# print("Area of rectangle is :",perimeter_rect())

# Create a function area_circle(radius) that returns the area of a circle (use 3.14 for π).
# def area_circle():
#     pi=3.14
#     r=int(input("Enter the radius of circle: "))
    
#     return pi*r*r
# print("Area of circle is :",area_circle())

# Write a function celsius_to_fahrenheit(celsius) that converts Celsius to Fahrenheit.
# def celsius():
#     temp=float(input("Enter the temperature in Celsius: "))
#     return (temp* 9/5)+32
# print("Temperature in Fahrenheit is: ",celsius())

# Write a function fahrenheit_to_celsius(fahrenheit) that converts Fahrenheit to Celsius.
# def fahrenheit():
#     temp=float(input("Enter the temperature in Celsius: "))
#     return (temp-32)* 5/9
# print("Temperature in celsius is: ",fahrenheit())

# Create a function count_digits(num) that returns the number of digits in a given integer.
# def count_digit():
#     num=int(input("Enter a number: "))
#     count=0
#     while num>0:
#         num = num //10 
#         count+=1
#     return count
            
# print("The count of digit is :",count_digit())    

# Write a function reverse_number(num) that returns the reversed number.

# def reversed():
#     num = int(input("Enter a number: "))
#     reversed_num=0
#     while num >0 :
#         lst_dig=num%10
#         reversed_num=(reversed_num*10)+lst_dig
#         num= num//10
#     return reversed_num
# print("The reversed number is: ",reversed())

# def reversed_easy():
#     num_str = input("Enter a number: ")
#     return int(num_str[::-1])
# print(reversed_easy() )   

# Create a function sum_of_digits(num) that returns the sum of all digits in a number.
def sum_digit():
    num=int(input("Enter a number: "))
    total_sum=0
    while num >0:
        lst_dig=num%10
        num= num//10
        total_sum=total_sum+lst_dig
    return total_sum
print(sum_digit())   

# Write a function is_palindrome(num) that returns whether a number is a palindrome.
# def is_palindrom(num):
#     original=num
#     reversed_num=0
#     while num >0 :
#         lst_dig=num%10
#         reversed_num=(reversed_num*10)+lst_dig
#         num= num//10
#     if reversed_num == original:
#         return "The number is Palindrome"
#     else :
#         return "The number is not Palindrome"
# print(is_palindrom(121))    

def is_palindrome_clean(num):
    original = num
    reversed_num = 0
    while num > 0:
        reversed_num = (reversed_num * 10) + (num % 10)
        num //= 10
    return reversed_num == original
print(is_palindrome_clean(121))

# Create a function gcd(a, b) that finds the greatest common divisor using a loop.
def gcd(a, b):
    while b > 0:
        a, b = b, a % b  
    return a
print("GCD of 48 and 18:", gcd(48, 18)) 

# Write a function lcm(a, b) that finds the least common multiple.
def lcm(a, b):
    return (a * b) // gcd(a, b)
print("LCM of 12 and 18:", lcm(12, 18))

# Create a function calculate_bill(unit_price, quantity) that returns the total bill amount.
def calculate_bill(unit_price, quantity):
    total_bill = unit_price * quantity
    return total_bill
print("Total Bill Amount: ₹", calculate_bill(120, 5))

# Write a function employee_salary(basic_salary, bonus) that returns the final salary after adding the bonus.
def employee_salary(basic_salary, bonus):
    final_salary = basic_salary + bonus
    return final_salary
print("Final Employee Salary: ₹", employee_salary(50000, 5000))