states= ["Haryana","Punjab","Rajasthan","J&k","Tripura","UP"]
def line(list_):
    element= list(states)
    return element
print(line(states))

def for_list(list_1):
    for item in list_1:
        print(item,end=", ")

for_list(states)


# find factorial of a number
print()
def fact(n):
    if n<=0 :
        return 1
    else:
        return n*fact(n-1)
    
print("The factorial of n is :",fact(5))    

def cal_fact(n):
    factorial=1
    for i in range(1,n+1):
        factorial*=i
    print(factorial)

cal_fact(5)  

# convertor:
def convertor(usd_val):
    inr_val=usd_val*83
    print(usd_val,"USD =", inr_val, "INR")

convertor(1)
convertor(5)

def odd_even(n):
    if n%2 ==0:
        print("Even")
    else:
        print("Odd")
odd_even(12)     

# recursion  Questions
# Write a recursive function to claculate the sum of first n natural numbers.
def cal_sum(n):
    if n<=0:
        return 0
    else:
        return  cal_sum(n-1)+n
print(cal_sum(5))    

# Write a recursive function to print all elements in a list 
# Hint: use list and  index as parameter
def print_Ele(list,idx=0):
    if idx== len(list):
        return
    print(list[idx])
    print_Ele(list,idx+1)

fruits =["apple", "banana","mango","Litchi","Pineapple"]
print_Ele(fruits)

# reversing a string
# def Re(s):
#     if s=="":
#         return s
#     else:
#         return Re(s[1:]+s)
    
# print(Re("Car"))   

# check spaces in a string 
def space(s):
    if s== "":
        return 0
    else:
        if s[0]==" ":
            return 1+space(s[1:])
        else:
            return 0+space(s[1:]) 

print(space("Hello Python World "))  

# print numbers upwards
def print_up(n):
    if n<=0:
        return 
    else:
        print_up(n-1)
        print(n)

print_up(3)    
    

#  Problem 2: Count Items in a List (Length Finder)Goal: Write a recursive function that counts the total number of items in a list without using Python's built-in len() function.
# Function Name: count_items(lst)
# Expected Output: count_items([10, 20, 30]) should return 3.
# 
# Hint 1 (Base Case): What is the simplest, emptiest version of a list? How many items are in it?
# Hint 2 (Recursive Case): If the list isn't empty, count the current first item as 1, shrink the list using slicing lst[1:], and add them together.📋
def count_items(list):
    if list == []:
        return 
    else:
        return 1+ count_items(list[1:])

print(count_items(fruits))    

#  Problem 3: Double Every Number (List Transformation)Goal: Write a recursive function that takes a list of numbers and returns a new list where every single number is multiplied by 
# 2.Function Name: double_list(lst)
# Expected Output: double_list([1, 2, 3]) should return [2, 4, 6].
# Hint: Your base case should return an empty list []. Your recursive case should take the first number, double it, wrap it in brackets like [lst * 2], and glue (+) it to the recursive call of the remaining list.
