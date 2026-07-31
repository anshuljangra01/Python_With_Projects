import sys
sys.setrecursionlimit(200)
print(sys.getrecursionlimit())

# #Clear_basics
# def Total_sum(n):
#     if n==1:
#         return 1
#     else:
#         return n+Total_sum(n-1)

# print("The Sum of total numbers is :",Total_sum(5))

# def multiply(n):
#     if n==1:
#         return 1
#     else:
#         return n*multiply(n-1)
    
# print("The multiplication result is :",multiply(5))    

# # length of a stirng :
# def length(word):
#     if word == "":
#         return 0
#     else:
#         return 1+ length(word[1:])
# print(length("hello"))  

# # count Vowels
# def vowels(s):
#     if s=="":
#         return 0
#     else:
#         lower_case= s[0].lower()
#         if lower_case in "aeiou":
#             return 1+vowels(s[1:])
#         else:
#             return 0 + vowels(s[1:])
# print(vowels("apple"))

# 🟢 Basic Level
# 1. Factorial of a NumberWrite a recursive function factorial(n) that returns the product of all positive integers from 1 up to n.
# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print("The factorial of a number is: ",factorial(5))
# # 2. Sum of Array/List ElementsGiven a list of integers, find the sum of all elements using recursion instead of a loop or the built-in sum() function.
# def recursive_sum(numbers):
#     if len(numbers)==0:
#         return 0
#     else:
#         return numbers[0]+ recursive_sum(numbers[1:])
# num_list=[1,2,3,4,5,6]
# print("The sum of numbers is :",recursive_sum(num_list))

# 🟡 Intermediate Levels (String & Array Manipulation)
# 3. Reverse a StringWrite a recursive function reverse_string(s) that takes a string and returns it backwards.
# Example Input: "hello"
# Expected Output: "olleh"
      

# def reverse_string(string_):
#     if len(string_)<=1:
#         return string_
#     else:
#         return string_[-1]+reverse_string(string_[:-1])
    
# print(reverse_string("hello")) 

# 4. Count Digits of a NumberGiven an integer n, write a recursive function to count the total number of digits it contains.
# Example Input: 12345
# Expected Output: 5

# def count_digt(n):
#     if n<=1:
#         return n    
#     else:
#         return  n+count_digt((n%10)//10)
    
# print(count_digt(123))    


        
# 5. Check if a String is a Palindrome
# Write a recursive function that returns True if a string reads the same backward as forward, and False otherwise.


# 🟠 Hard Levels (Mathematical & Subsets)
# 
# 6. Fibonacci Number (N-th Term)Write a recursive function fib(n) that returns the n-th number in the Fibonacci sequence (0, 1, 1, 2, 3, 5, 8, 13...).
# Example Input: 6
# Expected Output: 8
def fib(n):
    if n==0 or n==1:
        return 0
    else:
        return  n-1+fib(n-2)
print(fib(6))    

# 7. Power Function (\(a^{b}\))Implement a recursive function power(base, exp) that computes \(base^{exp}\) without using the ** operator or math.pow(). 
# Bonus point: can you make it run in \(O(\log n)\) time?Example Input: base = 2, exp = 5
# Expected Output: 32

# 8. Generate All Subsets (Power Set)Given a list of unique elements, write a recursive function to return all possible subsets (the power set).
# Example Input: [1, 2]
# Expected Output: [[], [1], [2], [1, 2]]

# 🔴 Advanced Levels (Interview Questions)

# 9. String PermutationsWrite a recursive function that generates all possible re-arrangements (permutations) of characters in a string.
# Example Input: "abc"
# Expected Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
# 
# 10. Tower of HanoiImplement the classic Tower of Hanoi solver for n disks. The function should print out the step-by-step instructions to move disks from Source Rod A to Destination Rod C using an auxiliary Rod B.
# Example Input: n = 2
# Expected Output:textMove disk 1 from A to B
# Move disk 2 from A to C
# Move disk 1 from B to C

# def number(n):
#     if n<=0:
#         return ["Liftoff!"]
        
    
#     else:
#         return  [n] + number(n-1)  
    
# print(number(5))

# # string reversal 

# def str_reverse(s):
#     if len(s)<=1:
#         return s
#     else:
#         return  s[-1]+str_reverse(s[:-1])
# print(str_reverse("hello"))    

    
