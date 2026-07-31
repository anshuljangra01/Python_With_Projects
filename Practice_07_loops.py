# 1. Print Even Numbers
# Using a for loop and range(), print all even numbers from 1 to 100.

# for r in range(2,101,2):
#     print(r)
# print("")
# for i in range(1, 101):
#     if i % 2 == 0:
#         print(i)

# 2. Sum of Odd Numbers
# Using a while loop, find the sum of all odd numbers from 1 to N.
# n=int(input("Enter a number: "))
# i=1
# sum=0
# while i<n:
#     if i%2 !=0:
#      sum+=i
#     i+=1 
# print(f"The sum of odd numbers are: {sum} ")   
#  
# 3. Multiplication Table
# Input a number and print its multiplication table from 1 to 10 using a for loop.
# Example:
# Input: 7
# Output: 
# 7 x 1 = 7
# 7 x 2 = 14
# ...
# 7 x 10 = 70
# num =int(input("Enter a number: "))
# for i in range(1,11):
# #    print(num*i)
#    print (f"{num} * {i} = {num*i}")


# 4. Count Positive, Negative, and Zero
# Take 10 integers from the user using a loop and count:
# Positive numbers
# Negative numbers
# Zeros
# positive =0
# negative =0
# zero=0
# for num in range(10):
#    num= int(input(" Enter a number: "))
#    if num>0:
#      positive+=1
#    elif num<0:
#      negative+=1
#    else:
#      zero+=1
# print(f" Count of positive is {positive}")         
# print(f" Count of negative is {negative}")         
# print(f" Count of zero is {zero}")         
         

# 5. Reverse Counting
# Using range(), print numbers from 100 to 1.
# for i in range(100,0,-1):
#   print(i)

# 6. Factorial
# Input a number and calculate its factorial using a while loop.
# Example:
# Input: 5
# Output: 120
# num =int(input("Enter a number: "))
# fact=1
# for i in range(1,num+1):
#   fact*=i
# print(f"The factorial of {num} is {fact}")  

# 7. Count Digits
# Input an integer and count the number of digits using a while loop.
# Example:
# Input: 987654
# Output: 6
# num =int(input("Enter a number: "))
# count =0
# while num > 0:
#     count += 1
#     num = num // 10 

# print(f"Total digits in {num} is: {count}")

# 8. Reverse a Number
# Input a number and print it in reverse.
# Example:
# Input: 4567
# Output: 7654

num =input("Enter a number: ")
# num_str=str(num)
reversed_num = ""

for digit in num:
    reversed_num = digit + reversed_num
print(f"Reversed: {reversed_num}")
# print(num)

# 9. Palindrome Number
# Check whether a number is a palindrome using loops.
# Example:
# 121 → Palindrome
# 123 → Not Palindrome
num = input("Enter a number: ")
reversed_num = ""

for digit in num:
    reversed_num = digit + reversed_num

if num == reversed_num:
    print("Palindrome")
else:
    print("Not Palindrome")


# 10. Sum of Digits
# Input a number and find the sum of its digits.
# Example:
# Input: 572
# Output: 14
num = input("Enter a number: ")
total_sum = 0

for digit in num:
    total_sum += int(digit)

print(f"Output: {total_sum}")


# 11. Product of Digits
# Input a number and calculate the product of all its digits.
# Example:
# Input: 234
# Output: 24
num = input("Enter a number: ")
product = 1

for digit in num:
    product *= int(digit)

print(f"Output: {product}")

# 12. Print Squares
# Using a for loop and range(), print the squares of numbers from 1 to 20.
# Example:
# 1
# 4
# 9
# 16
# ...
# 400
for i in range(1, 21):
    print(i * i)


# 13. Number Pattern
# Print the following pattern:
# 1
# 12
# 123
# 1234
# 12345
row_str = ""
for i in range(1, 6):
    row_str += str(i)
    print(row_str)


# 14. Star Pattern
# Print:
# *
# **
for i in range(1, 4):
    print("*" * i)

# *
# **
# ***

# 15. Prime Number Check
# Input a number and determine whether it is prime using a loop.
# Example:
# Input: 29
# Output: Prime
num = int(input("Enter a number: "))
is_prime = True

for i in range(2, num):
    if num % i == 0:
        is_prime = False

if num > 1 and is_prime:
    print("Prime")
else:
    print("Not Prime")


# 16. Print All Prime Numbers
# Print all prime numbers between 1 and 100.
for num in range(2, 101):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
    if is_prime:
        print(num, end=" ")

# 17. Find Largest Number
# Take 8 numbers from the user and find the largest without using max().
largest = int(input("Enter number 1: "))

for i in range(2, 9):
    num = int(input(f"Enter number {i}: "))
    if num > largest:
        largest = num

print(f"Largest is: {largest}")


# 18. Count Vowels and Consonants
# Input a string and count:
# Vowels
# Consonants
# Ignore spaces and digits.
# Example:
# Input: Python Programming
# Output:
# Vowels = 4
# Consonants = 13
text = input("Enter a string: ").lower()
vowels = 0
consonants = 0

for char in text:
    if char.isalpha():
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

print(f"Vowels = {vowels}")
print(f"Consonants = {consonants}")


# 19. Count Frequency of a Character
# Input a string and a character. Count how many times that character appears.
# Example:
# Input:
# String = "banana"
# Character = a
# Output:
# 3
text = input("String = ")
char_to_find = input("Character = ")
count = 0

for char in text:
    if char == char_to_find:
        count += 1

print(count)


# 20. Simple Number Guessing Game
# Store a secret number:
# secret = 25
# Use a while loop to repeatedly ask the user to guess until they enter the correct number.
# Display:
# "Too High"
# "Too Low"
# "Correct!"
secret = 25
guess = 0

while guess != secret:
    guess = int(input("Guess the number: "))
    if guess > secret:
        print("Too High")
    elif guess < secret:
        print("Too Low")

print("Correct!")
# or 
import random
# We are going to write a program that generates a random number and asks the user to guess it .
#  if the player's guess is higher that than the actual number , the program display's "Lower number please". Similarly , if the user's guess is too low, the programe prints "Higher number please". When the user guesses the correct nubmer, the program display the number of guesses the player used to arrive at the nubmer
# Hint: Use the random module.

n=random.randint(1,100)
a=-1
guesses=1
while(a !=n): 
    a= int(input("Guess the number:"))
    if(a> n):
      print("Lower the nubmer Please")
      guesses +=1
    elif(a<n):
      print("Higher the number please")
      guesses +=1

print(f"You have guessed the number {n} correctly in {guesses} attempt")  