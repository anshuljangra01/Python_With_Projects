# 1. Even or Odd
# Write a program to check whether a number is even or odd using the modulus (%) operator.

# num=int(input("Enter a nubmer: "))
# if num==0:
#     print("the number is zero")
# elif num %2 ==0:
#     print("The number is Even")
# elif num%2 !=0:
#     print("the number is odd")
# else:
#     print("wrong input")        

# 2. Largest of Three Numbers
# Take three integers as input and print the largest number using nested if.

# n1=int(input("Enter first number:"))
# n2=int(input("Enter second number:"))
# n3=int(input("Enter third number:"))
# if n1 >n2 and n1>n3:
#     print(f"n1 {n1} is the largest nubmer")
# elif n2>n1 and n2>n3:
#     print(f"n2 {n2} is the largest nubmer")
# else:
#     print(f"n3 {n3} is the largest number")        

# 3. Leap Year Checker
# Write a program to determine whether a given year is a leap year.
# Hint:
# Divisible by 400 → Leap year
# Divisible by 100 → Not a leap year
# Divisible by 4 → Leap year

# year= int(input("Enter  an year: "))
# if((year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)):
#     print(f"{year} is a leap year")
# else:
#      print(f"{year} is not a leap year")

# 4. Grade Calculator
# Input marks (0–100) and display:
# A: 90–100
# B: 80–89
# C: 70–79
# D: 60–69
# F: Below 60

# marks=int(input("Enter your marks:"))
# if marks>=90:
#     print("Grade A ")
# elif marks>=80:
#     print("Grade B ")
# elif marks>=70:
#     print("Grade C ")
# elif marks>=60:
#     print("Grade D ")
# elif marks>40:
#     print("Grade F ")
# else : 
#     print("Fail")    


# 5. Positive, Negative, or Zero
# Check whether the entered number is positive, negative, or zero.

# number=int(input("Enter a nubmer: "))
# if number >0:
#     print("The number is positive: ")
# elif number<0:
#     print("The nubmer is negative: ")
# else:
#     print("the number is zero")


# 6. Password Strength Checker
# Input a password and check:
# Length ≥ 8
# Contains at least one digit
# Contains at least one uppercase letter
# Print "Strong" or "Weak"

# password=input("Enter your password: ")
# # password.isdigit== False
# # password.isupper==False 
# if len(password)>=8 and password.isdigit== True and password.isupper==True :
#     print(f"{password} is strong ")
# else :
#     print(f"password is week")   
password="Python123"
if len(password)>=8:
    if any(ch.isdigit() for ch in password):
        if any(ch.isupper() for ch in password):
            print("Strong password")
        else:
            print("weak Password")
    else:
        print("Weak Passwprd")
else:
    print("weak Password")                    


# 7. Vowel or Consonant
# Input a single alphabet and determine whether it is a vowel or consonant.
# Also check if the input is actually an alphabet.
char = input("Enter a character: ")
char =char.lower()
if char.isalpha() and len(char)==1:
    if char == "a" or char == "e" or char == "i" or char == "o" or char == "u":
        print("The character is vowel")

    else:
        print("The character is Consonant")
else: 
    print(" It is not a character OR not a single character ")            


# 8. Simple Calculator

# Input two numbers and an operator (+, -, *, /, %) and perform the operation using if-elif-else.
num1=int(input("Enter a number: "))
num2=int(input("Enter second number: "))
operator=input("Enter operator: ")

if operator =="+":
    print("The sum is :",num1+num2)
elif operator == "-":
    print("The difference is: ",num1-num2)    
elif operator == "*":
    print("The multiplication is: ",num1*num2)    
elif operator == "/":
    print("The division is: ",num1/num2)    
elif operator == "%":
    print("The modulas is: ",num1%num2)  
else:
    print("you enter wrong input or wrong operator ")      
# 9. Eligible for Driving License
# Take age as input.
# Below 18 → Not Eligible
# 18 or above → Eligible
# If age is negative, print "Invalid Age".
age=int(input("Enter your age: "))
if age<0:
    print("Invalid age")
elif age<18: 
    print("you are not Eligible for Licence")
else:
    print("You are Eligible for Licence")    

# 10. Number Range Checker
# Check if a number lies:
# Between 1 and 50
# Between 51 and 100
# Greater than 100
# Less than 1
num3=int(input("Enter a number: "))
if num3<1:
    print("The Number is less than 1")
elif num3 >=1 and num3 <=50:
    print("The nubmer is between: 1 and 50")
elif num3 >=51 and num3<=100:
    print("The numbre is between: 51 and 100")
elif num3 >100:
    print("The number is greater than 100")    
else:
    print("you enter wrong input")

# 11. Login System
# Create a login system.
# Correct credentials:
# Username: admin
# Password: python123
# Use nested if statements.

username=input("Enter username: ")
password =input("Enter Password: ")

if username == "admin":
    if password == "python123":
        print("Access authorised")
    else:
     print("Access Denied: Incorrect password.")    
else:
    print("Access Denied: Username not found.")    

# 12. Triangle Type
# Input three sides and determine whether the triangle is:
# Equilateral
# Isosceles
# Scalene
# Also check whether the triangle is valid.
a = float(input("Enter length of side A: "))
b = float(input("Enter length of side B: "))
c = float(input("Enter length of side C: "))

if (a + b > c) and (a + c > b) and (b + c > a):
    
    if a == b == c:
        print("It is an Equilateral Triangle.")
    elif (a == b) or (b == c) or (a == c):
        print("It is an Isosceles Triangle")
    elif a != b and b != c and a != c:
        print("It is an scalene Triangle")
    else:
        print("It may be other type of Triiangle")
else:
    print("Enter valid sides of a tirangle")            


# 13. Electricity Bill
# Calculate electricity bill:
# First 100 units → ₹5/unit
# Next 100 units → ₹7/unit
# Above 200 units → ₹10/unit
unit = int(input("Enter number of Units: "))

if unit < 0:
    print("You enter incorrect Units ")
else:
    if unit <= 100:
        bill = 5*unit
    elif unit <= 200:
       
        bill = (100 * 5) + ((unit - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((unit - 200) * 10)
        
    print("Your Total electricity Bill is ", bill)


# 14. Shopping Discount
# Input total purchase amount.
# Above ₹5000 → 20% discount
# Above ₹2000 → 10% discount
# Otherwise → No discount
# Display the final bill.
amount =int(input("Enter total purchase amount: "))
if amount <0:
    print("Wrong amount input ")
else:
    if amount >=5000:
        discount=amount*0.20
        print("The Final bill is :",amount-discount)
    elif amount>=2000:
        discount=amount*0.10
        print("The Final bill is :",amount-discount)
    else:
        print("The Final bill is :", amount)


# 15. BMI Category
# Input weight (kg) and height (m).
# Calculate BMI and print:
# Underweight
# Normal
# Overweight
# Obese
height=float(input("Enter your Height in meters (M): "))
weight=float(input("Enter your Weight in KG: "))
if height <= 0 or weight <= 0:
    print("Invalid Input: Height and weight must be greater than zero.")
else:    
    bmi = weight / (height* height)
    if bmi < 18.5:
        print("Category: Underweight")
    elif 18.5 <= bmi <= 24.9:
        print("Category: Normal")
    elif 25.0 <= bmi <= 29.9:
        print("Category: Overweight")
    else:
        print("Category: Obese")

# 16. ATM Withdrawal
# Input:
# Account balance
# Withdrawal amount
# Conditions:
# Amount must be a multiple of 100.
# Balance must be sufficient.
# Otherwise print an appropriate message.
Balance =float(input("Enter your Bank Balance"))
withdrawal =float(input("Enter Withdrawal amount"))
if withdrawal <= 0:
    print("Transaction Failed: Invalid withdrawal amount.")
elif withdrawal % 100 != 0:
    print("Transaction Failed: Please enter an amount in multiples of 100 (e.g., 100, 500, 2000).")
elif withdrawal > Balance:
    print("Transaction Failed: Insufficient funds in your account.")  
else:
    Balance -= withdrawal
    print("Transaction Successful!")
    
    print(f"Remaining Account Balance: ₹{Balance:.2f}")


# 17. Find the Middle Number
# Input three different numbers and print the middle value (neither largest nor smallest).
n1 =int(input("Enter a nubmer: "))
n2 =int(input("Enter second nubmer: "))
n3 =int(input("Enter a nubmer: "))

if (n2 < n1 < n3) or (n3 < n1 < n2):
    print("N1 is the middle number")
elif (n1 < n2 < n3) or (n3 < n2 < n1):
    print("N2 is the middle nubmer")
else:
    print("N3 is the middle number")    
# 18. Character Checker
# Input a single character and determine whether it is:
# Uppercase letter
# Lowercase letter
# Digit
# Special character
char = input("Enter a single character: ")

if len(char) != 1:
    print("Error: Please enter exactly one character.")
else:
    if char.isupper():
        print(f"'{char}' is an Uppercase letter.")
    elif char.islower():
        print(f"'{char}' is a Lowercase letter.")
    elif char.isdigit():
        print(f"'{char}' is a Digit.")
    else:
        print(f"'{char}' is a Special character.")


# 19. Admission Eligibility
# A student is eligible if:
# Marks ≥ 75
# Age ≤ 21
# If marks ≥ 90 and age ≤ 18, print "Scholarship Eligible".
# Otherwise print the appropriate result.

marks = int(input("Enter your marks (0-100): "))
age = int(input("Enter your age: "))

if marks < 0 or marks > 100 or age <= 0:
    print("Invalid Input: Please check marks or age values.")
else:
   
    if marks >= 90 and age <= 18:
        print("Admission Approved: Scholarship Eligible!")
   
    elif marks >= 75 and age <= 21:
        print("Admission Approved: Standard Eligible.")
        
    else:
        print("Admission Denied: Criteria not met.")

# 20. Online Food Order
# Create a food ordering system.
# Menu:
# Pizza → ₹300
# Burger → ₹150
# Pasta → ₹200
# If bill > ₹500:
# Premium Member → 20% discount
# Normal Customer → 10% discount
# Otherwise, no discount.

print("--- Menu ---")
print("1. Pizza  - ₹300")
print("2. Burger - ₹150")
print("3. Pasta  - ₹200")

choice = input("Select an item (1/2/3 or type the name): ").strip().lower()

# 1. Determine Item Base Price
bill = 0
if choice == "1" or choice == "pizza":
    bill = 300
elif choice == "2" or choice == "burger":
    bill = 150
elif choice == "3" or choice == "pasta":
    bill = 200
else:
    print("Invalid choice selected.")

if bill > 0:
    print(f"Initial Bill: ₹{bill}")
    
    if bill > 500:
        member_type = input("Are you a Premium Member? (yes/no): ").strip().lower()
        
        if member_type == "yes":
            discount = bill * 0.20
            print("20% Premium Discount Applied!")
        else:
            discount = bill * 0.10
            print("10% Regular Discount Applied!")
            
        bill -= discount

    else:
        print("No discount applied (Bill must be greater than ₹500).")
        
    print(f"Final Amount to Pay: ₹{bill:.2f}")
 



