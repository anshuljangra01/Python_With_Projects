# import math

# # x=abs(4,3)
# # print(x)

# x=pow(4,3)
# print(x)

# # math module 

# x=math.sqrt(64)
# print(x)

# x=math.ceil(64)
# print(x)
# x=math.floor(64)
# print(x)

# x=math.pi
# print(x)

##************************* Functions ********************
# def my_fun():
#     print("hello From a function")

# my_fun()


def temp(farh):
    return (farh-32)*5/9

print(temp(43))
print(temp(99))
print(temp(98))



def grade_sys():
    Marks =int(input("Enter your marks: "))
    if Marks>=90:
        print("Grade A ")
    elif Marks>=80:
        print("Grade B ")
    elif Marks>=70:
        print("Grade C ")
    elif Marks>=60:
        print("Grade D ")
    elif Marks>40:
        print("Grade F ")
    else :  print("Fail") 

# grade_sys()     

# for i in range(3):
#     grade_sys()


def add (a,b):
    print(a+b)
    return a+b 

c= add(6,4)
print(c)

# ********************************************* Default parameter values *************************************************

def greet (name= "user"):
    print("hello", name)

greet()    
greet("Aman")   

# ***************** Key word agrument passing **********************

def greet (name= "user", city ="Haryana"):
    print("hello", name, city)

greet() 
greet("Sameer")
# how to use keyword agrument   
greet (city="Delhi", name="Jai")

#  lambda function 
add= lambda a,b: a+b
print(add(7,8))



