
# Arithmetic Operators (10 Questions)

# Take two numbers and print:
# Sum ,Difference ,Product ,Division ,Floor Division , Modulus ,Power
# a= 15
# b= 4

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a ** b)
# print(a // b)

# Find the area and perimeter of a rectangle.

# l=int(input("Enter the length: "))
# b=int(input("Enter the breadth: "))
# area= l*b
# perimeter= 2*(l+b)
# print(f"Area of rectangle is : {area}")
# print(f"Parameter of rectangle is : {perimeter}")


# Convert total seconds into:
# Hours , Minutes and Remaining seconds

# sec=int(input("Enter the total seconds: "))
# hours= sec//3600
# minutes=(sec%3600)//60
# remain_sec=sec % 60

# print(f" {hours} hour:{minutes} min :{remain_sec} sec")


# Given a 4-digit number, find the sum of its digits using arithmetic operators only.
# number=int(input("Enter a 4-digit nubmer: "))
# d1=number // 1000
# d2=(number // 100)%10
# d3=(number // 10)%10
# d4=number%10
# sum=d1+d2+d3+d4
# print(F"The sum of digits is: {sum}")


# # Find the average of 5 numbers.
# n1=int(input("Enter a number:"))
# n2=int(input("Enter a number:"))
# n3=int(input("Enter a number:"))
# n4=int(input("Enter a number:"))
# n5=int(input("Enter a number:"))
# avg=(n1+n2+n3+n4+n5)/5
# print(f"The average of these number is : {avg}")


# Calculate simple interest:

# SI = (P × R × T) / 100
# price=int(input("Enter total Price:"))
# rate=int(input("Enter rate percentage: "))
# Time=int(input("Enter the total time in years: "))
# SI = (price*rate*Time) / 100
# print(f"The simple interst on given data is : {SI}")

# Calculate compound interest for:
# A = P * (1 + R/100) ** T
# A =price * (1 + rate/100) ** Time
# print(f"The compound interst on given data is : {A}") 


# Convert temperature from Celsius to Fahrenheit.
# C= float(input("Enter the temperature in Celsius C°: "))
# F = (C * 9/5) + 32
# print(f"The temperature in Fahrenheit is : {F}F°")

# Given total candies and number of students, find:
# Candies per student
# Remaining candies

# total_candies=int(input("Enter the TOtal number of candies: "))
# total_students=int(input("Enter the TOtal number of students: "))

# candies_per_student = total_candies // total_students
# remaining_candies = total_candies % total_students

# print(f"Each student gets: {candies_per_student} candies")

# print(f"Candies left over: {remaining_candies} candies")

# Swap two numbers without using a third variable.
# a=5
# b=10
# a,b=b,a
# print(f"a= {a}, b= {b}")

# a=a^b
# b=a^b
# a=a^b
# print(f"a= {a} , b={b}")

# Comparison Operators (10 Questions)
# Check whether two numbers are equal.
# x=10
# y=20
# z=10
# print(x==y)

# Check whether first number is greater than second.
# print(x>y)

# Check whether first number is smaller than second.
# print(x<y)
# print("")

# Compare three numbers and print results of all comparisons.
# print(x==y==z)
# print(x==z==y)
# print(x==y!=z)
# print(x!=y==z)
# print(x==z!=y )
# print("")
# print(x>y>z)
# print(x<y<z)
# print(x>y<z)
# print(x<y>z)
# print("")
# print(x>=y>=z)
# print(x<=y<=z)
# print(x>=y<=z)
# print(x<=y>=z)

# Check whether a number is between 10 and 100 using comparison operators.
# n=int(input("Enter a nubmer: "))
# number=10<n<100
# print(f"The number is between 10 and 100 {number}")

# Check whether square of a number is greater than 100.
# n1=int(input("Enter a number:"))
# square=n1*n1
# print(square>100)


# Check whether a number is positive, negative, or zero using comparison expressions only (no if).
# num =int(input("Enter a number"))
# positive=num>0
# negative=num<0
# zero=num==0
# print(f"The number is positive {positive}")
# print(f"The number is negative {negative}")
# print(f"The number is zero {zero}")

# Compare ages of two people and print comparison results.
# p1=int(input("Enter your age: "))
# p2=int(input("Enter your age: "))
# comp=p1>p2 
# comp2=p2>p1
# print(f" Person a is elder than person b {comp}")
# print(f" Person b is elder than person a {comp2}")

# Check whether two expressions produce the same value.
# exp1 = 2 + 3 * 5 
# exp2 = 5 + 10    
# result = exp1 == exp2
# print(f"Is {exp1} equal to {exp2}? -> {result}")

# Compare area of two rectangles.
# l1=int(input("Enter the length of first rectangle: "))
# b1=int(input("Enter the breadth of first rectangle: "))
# l2=int(input("Enter the length of second rectangle: "))
# b2=int(input("Enter the breadth of second rectangle : "))
# area1= l1*b1
# area2= l2*b2
# result_=area1 == area2
# print(f"Area of both rectangles is equal?: {result_}")

# ************** Logical Operators (10 Questions)

# Check whether a number is greater than 10 and less than 50.
# number=45 
# gt_ls=number > 10 and number < 50
# print(f"The {number} is between the 10 and 50 : {gt_ls}")

# Check whether a number is divisible by 2 and 5.
# dividend=int(input("Enter the Dividend: "))
# result =bool(dividend/2 and dividend/5)
# print(f"Is dividend {dividend} is divicsible by 2 and 5: {result}")

# Check whether a number is divisible by 3 or 7.
# dividend=int(input("Enter the Dividend: "))
# result = bool(dividend/3 and dividend/7)
# print(f"Is dividend {dividend} is divicsible by 3 and 7: {result}")

# Verify:
# age > 18 and salary > 30000]
# age=int(input("Enter your age: "))
# salary=int(input("Enter your salary in rupees💸 : "))
# print(age>18 and salary>30000)
# # Verify:
# # marks >= 40 and attendance >= 75
# marks=int(input("Enter your marks: "))
# attendance=int(input("Enter your attendance in percentage:"))
# print(bool(marks>=40 and attendance>=75))

# Check:
# username == "admin" and password == "1234"
# username=input("Enter USERNAME: ")
# password=int(input("Enter Password:"))
# check= username== "admin" and password==1234
# print("Checking the username and password ............")
# print(f"Username and password are match {check}")
# # Check whether a character is a vowel using or.
# char= input("Enter a character")
# vowel=  char=="a" or "e" or "i" or "o" or "u" 
# print(f"The character is vowel {vowel} ")

# Verify:
# x > y or y > z
x= 4
y=5 
z=3
print(x>y or y>z)

# Reverse a Boolean result using not.
print(x == y)
print(x != y)

# Create a complex expression using all three:
# and, or, not
is_raining=False
is_sunny=True
is_cloudy=True

go_out_side= is_sunny or (is_cloudy and not is_raining)
print("should i go to outside ?",go_out_side)


# ************Identity Operators (10 Questions)*****

# Create two variables referring to the same list and check is.
list1=[1,2,3]
list2=list1
print("same list reference:", list1 is list2)

# Create two separate lists with same values and check is.
list3=[1,2,3]
print("saprate list with same value:",list1 is list3)

# Create two variables pointing to same tuple and verify identity.
tuple1=(1,2,3,4)
tuple2=(1,2,3,4)
print('they are same tuple: ',tuple1 is tuple2)

# Create a variable with None and check:
# x is None
a=None
print("check a is none: ", a is None)

# Create three references to the same list and verify identities.
original_list=[1,2,3,4,5]
ref1=original_list
ref2=original_list
print("Match all reference :",original_list is ref1 is ref2)
# Check is not between two different dictionaries.
dict1={
    "name":"jai",
    "city":"grugram",
}
dict2={
    "course" :"CCNA/CCNP",
    "Profession": "Netwrok Enginee"
}
print(" check two Different dictionary:", dict1 is not dict2)

# Create one string object and assign it to another variable. Check identity.
str1 = "hello"
str2 = str1
print(" Same string reference:", str1 is str2)

# Create two identical sets and test is.
set1 = {1, 2, 3}
set2 = {1, 2, 3}
print(" check two Identical sets:", set1 is set2)

# Create one nested list and assign its reference to another variable.
nested_list= [[1, 2], [3, 4]]
nested_list2= nested_list
print("Nested list reference:", nested_list is nested_list2)

# Check identity among three variables:
# a = b
# b = c
c= [10, 20]
b = c
a = b
print("10. Identity chain (a is b and b is c):", a is b and b is c)
#************ Membership Operators (10 Questions)


# Check whether a number exists in a list.
numbers = [10, 20, 30, 40]
print("Is 20 exists in the list?", 20 in numbers)
# Check whether a name exists in a list of names.
print("is name exists in the list",'name' in numbers)
# Check whether a character exists in a string.
word ="python"
print("is 'y' present in the word ","y"in word )
# Check whether a word exists inside a sentence.
sentence =" I know that | I don't know "
print("know is exist in this sentence:", "know" in sentence)
# Check whether a key exists in a dictionary.
user= {"username": "admin@123", "passsword": "12345"}
print("Does 'username' key exists in the dicitonary: ", "username" in user.keys())

# Check whether a value exists in a dictionary.
print("Does 'admin@123' value is exists in the dictionary: ", "admin@123" in user.values())

# Check whether an item exists in a tuple.
item=(1,2,3,4,5,6)
print("is item 5 is in the tuple",5 in item)

# Check whether a city exists in a set.
cities = {"New York", "London", "Tokyo"}
print("Is 'London' in the city set?", "London" in cities)
# Check whether a number exists in a range() object.
numbers_range = range(1, 10)
print("Is 5 inside the range", 5 in numbers_range)

# Create a shopping list and check whether a particular item is present using in and not in

shopping_list = ["milk", "bread", "vegetables", "apples"]
print("\n--- Shopping List Verification ---")
print("Is 'milk' on the shopping list:", "milk" in shopping_list)
print("Is 'chocolate' missing from the list:", "chocolate" not in shopping_list)


