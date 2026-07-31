# 1. Filter and Square

# Given a list of integers, filter out all even numbers and then return their squares using filter() and map() with lambda functions.
# num =[1,2,3,4,5,6,7,8]
# even =list(filter(lambda x: x%2 ==0 ,num))
# print(even)
# result =list(map(lambda x: x*x, filter(lambda x: x%2 ==0 ,num)))
# print(result)

# 2. Sort by Multiple Criteria
# Sort the following list of tuples:
# First by marks (descending)
# If marks are equal, sort by name (ascending)
# students = [
#     ("Alice", 85),
#     ("Bob", 92),
#     ("Charlie", 85),
#     ("David", 92),
#     ("Eva", 78)
# ]
# sorted_students=sorted(students,key=lambda x:(-x[1],x[0]))

# print(sorted_students)


# 3. Second Largest Number
# Given a list of integers, use lambda functions with sorted() to find the second largest unique number.
# numbers =set(num)
# unique_numbers = set(numbers)
# sorted_numbers = sorted(unique_numbers, key=lambda x: x)

# sec = sorted_numbers[-2]
# print(sec)

# 4. Filter Prime Numbers
# Use filter() and a lambda function (along with all()) to return only prime numbers from a list.
# numbers = [1, 2, 3, 4, 5, 11, 15, 16, 17, 20]
# primes = list(filter(lambda x: x > 1 and all(x % i != 0 for i in range(2, x)), numbers))

# print(primes)

# 5. Sum of Digits
# Given a list of integers, use map() and a lambda function to return the sum of digits of each number.
# Example:
# [123, 456, 789]
# Output:
# [6, 15, 24]

# numbers = [123, 456, 789]

# digit_sums = list(map(lambda x: sum(int(d) for d in str(x)), numbers))

# print(digit_sums)

# 6. Sort Strings by Number of Vowels
# Sort a list of strings based on the number of vowels they contain using sorted() and a lambda function.
# words = ["apple", "banana", "kiwi", "orange", "pear"]

# sorted_words = sorted(words, key=lambda x: sum(1 for char in x.lower() if char in "aeiou"))
# print(sorted_words)

# 7. Longest Word
# Use max() with a lambda function to find the longest word in a list.

# words = ["apple", "banana", "kiwi", "watermelon", "pear"]
# longest_word = max(words, key=lambda x: len(x))
# print(longest_word)

# 8. Highest Salary
# Given a list of employee dictionaries, find the employee with the highest salary using max() and lambda.
# employees = [
#     {"name": "Alice", "salary": 50000},
#     {"name": "Bob", "salary": 75000},
#     {"name": "Charlie", "salary": 62000}
# ]

# highest = max(employees , key=lambda x: x["salary"])
# print(highest)

# 9. Product of All Numbers
# Use reduce() and a lambda function to calculate the product of all numbers in a list.
# from functools import reduce
# number= [1,2,3,4,5,6]
# product =reduce(lambda x,y:x*y,number)

# print(product)

# 10. Remove Duplicate Words
# Given a sentence, remove duplicate words and sort the remaining words by their length using lambda.
# sentence = input("Enter a sentence: ")
# word =sentence.split()
# unique_word =set(word)
# sort =sorted(unique_word ,key=lambda x: len(x))
# print(sort)


# 11. Student Grade Classification
# Given a list of marks, use map() and lambda to classify students:
# 90+ → "A"
# 75–89 → "B"
# 60–74 → "C"
# Below 60 → "Fail"

# marks = [55,67,78,89,90,91,82]
# grade = list(map(lambda x: "A" if x>=90 else "B" if x>=75 else "C" if x>=60 else "Fail" , marks))

# print(grade)

# 12. Sort by Last Character
# Sort the following list according to the last character of each string.

# fruits=["apple", "banana", "kiwi", "orange", "grape"]
# last_char= sorted(fruits, key=lambda x:x[-1])

# print(last_char)


# 13. Filter Perfect Squares
# Given a list of numbers, return only perfect squares using filter() and lambda.
num= [1,2,4,6,7,8,9]

square =list(filter(lambda x: (x** 0.5)%1==0, num))
print(square)

# 14. Custom Sorting of Strings
# Sort strings according to:
# Length (ascending)
# Alphabetical order if lengths are equal.
words =["Aman", "Anurag","sameer","jai","Anshul","Diksha","Rajeev"]

length =sorted(words,key=lambda x:(len(x),x.lower()))
print(length)

# 15. Count Uppercase Letters
# Given a list of strings, use map() and lambda to count the number of uppercase letters in each string.

upper_case = list(map(lambda x:sum(1 for char in x if char.isupper()),words))

print(upper_case)

# 16. Filter Palindromes Longer Than 5 Characters
# Return only those strings that:
# are palindromes, and
# have more than 5 characters.
words =["radar","racecar","hello","kayak"]

palindrome = list(filter(lambda x: len(x)>5 and x==x[::-1],words))
print(palindrome)
# 17. Nested List Processing
# Given a nested list of numbers:
numbers = [
    [1, 2, 3],
    [4, 5],
    [6, 7, 8, 9]
]
# Use map() and lambda to calculate the sum of each inner list.
Total_sum= list(map(lambda x: sum(x),numbers))
print(Total_sum)

# 18. Dictionary Sorting
# Given a dictionary of student names and marks, convert it into a sorted list of tuples based on marks (highest first) using lambda.
student_info={
    "Anshul": 87,
    "Rajeev": 89,
    "Jai": 90,
    "Sameer": 88,
}

high_marks =sorted(student_info.items(),key= lambda x:x[1],reverse=True)
print(high_marks)

# 19. Chain Multiple Operations
# Given a list of integers:
# Keep only positive even numbers.
# Square each number.
# Sort the result in descending order.
# Use only higher-order functions (filter(), map(), sorted()) with lambda expressions.
numbers = [-1, 12, 3, 44, 13, -34, -5, 87]

multiple_oper = sorted(
    map(lambda x: x * x, filter(lambda x: x > 0 and x % 2 == 0, numbers)),
    reverse=True,
)
print(multiple_oper)


# 20. Sales Report (Challenge)
# Given a list of sales records:
sales = [
    ("Laptop", 55000, 2),
    ("Mouse", 700, 10),
    ("Keyboard", 1500, 5),
    ("Monitor", 12000, 3)
]
# Each tuple contains:
# Product Name
# Price
# Quantity Sold
# Using lambda functions:
# Calculate the total revenue (price × quantity) for each product.
# Sort the products by revenue in descending order.
# Display the product with the highest revenue.
report = list(map(lambda x:(x[0],x[1]*x[2]),sales))
sort_report =sorted(report,key= lambda x: x[1],reverse=True)
highest_rev= sort_report[0]
print("Full revenue Report",report)
print(" Report in Sort: ",sort_report)
print(" Highest reveue product: ",highest_rev)

# Bonus Challenge (Very Advanced)
# 21. Group Words by Length
# Sort words based on length and then alphabetically.
words =["Aman", "Anurag","sameer","jai","Anshul","Rajeev","kiwi","pear"]

group = sorted(words, key= lambda x: (len(x),x.lower()))
print(group)

# 22. Matrix Row Sum
# Given a matrix (list of lists), use map() and lambda to calculate the sum of each row.
matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
matrix_sum = list(map(lambda x:sum(x),matrix))
print(matrix_sum)

# 23. Top Three Students
# Find the top three students based on marks using sorted() and lambda.
top_three =sorted(student_info, key= lambda x: x[1] ,reverse=True)[:3]
print(top_three)

# 24. Multiple Condition Filtering
# From a list of numbers, return only those numbers that are:
# divisible by 3,
# not divisible by 5,
# and greater than 50.
numbers = [-1, 12, 3, 44, 13, -34, -5, 87]

condition =list(filter( lambda x: x%3==0 and x%5 !=0 and x >50 ,numbers))

print(condition)

# 25. Custom Report Generation
# Given a list of dictionaries containing student information (name, marks, attendance), use lambda functions to:
# Filter students with attendance above 75%.
# Sort them by marks.
# Display only their names.
students = [
    {"name": "Aditya", "marks": 85, "attendance": 80},
    {"name": "Boby", "marks": 92, "attendance": 65},
    {"name": "Jai", "marks": 78, "attendance": 85},
    {"name": "Sameer", "marks": 95, "attendance": 90}
]

report = list(map(lambda x: x["name"], 
    sorted(
        filter(lambda x: x["attendance"] > 75, students), 
        key=lambda x: x["marks"], 
        reverse=True
    )
))

print(report)

# Given a list of strings, filter out all words that do not start with the letter "P" (case-insensitive), and then convert the remaining words to uppercase using filter() and map().

string_list=["Python", "apple", "program", "banana", "Paper"]

filtered_list = list(map(
    lambda x: x.upper() ,filter(lambda x: x.startswith( "P") or x.startswith("p"), string_list)
))
print(filtered_list)

# You are given a list of dictionaries representing products. Sort the products based on their value ratio (Price divided by Rating) in ascending order (cheaper price per rating point comes first).

products = [
    {"name": "Gadget A", "price": 100, "rating":4},  
    {"name": "Gadget B", "price": 150, "rating":5},  
    {"name": "Gadget C", "price": 60, "rating":3}  
]

sorted_product= sorted(products,key= lambda x: x["price"]  / x["rating"] , reverse=False)

print(sorted_product)

# Given a list of sentences, use functional programming to keep only the words that are longer than 4 characters, and then find the total count of all such words combined using reduce().Example Input: ["The quick brown fox", "jumps over the lazy dog"]

sentences = ["The quick brown fox", "jumps over the lazy dog"]

words = "".join(sentences).split()

filtered_words= list(filter( lambda x: len(x)>=4 ,words))

total_count =len(filtered_words)

print(filtered_words)
print(total_count)

# Given a list of tuples representing geographical coordinates (latitude, longitude), filter out any coordinates where either value is negative. Then, use map() to round the remaining valid coordinates to 1 decimal place.Example Input: [(12.345, 45.678), (-1.2, 10.5), (89.912, -4.56), (0.0, 1.23)] 
# Expected Output: [(12.3, 45.7), (0.0, 1.2)]

coordinates=[(12.345, 45.678), (-1.2, 10.5), (89.912, -4.56), (0.0, 1.23)] 

valid_cords = filter(lambda x: x[0]>=0 and x[1]>=0,coordinates)

final_cords =list(map(lambda x: (round(x[0],1),round(x[1],1)),valid_cords))
print(final_cords)

# Challenge 5: Find the Second Most Expensive BookGiven a list of book dictionaries containing title and price, use sorted() with a lambda function to find the second most expensive book.Example Input:pythonbooks = [
#     {"title": "Book A", "price": 25},
#     {"title": "Book B", "price": 45},
#     {"title": "Book C", "price": 15},
#     {"title": "Book D", "price": 50}
# ]
# Use code with caution.Expected Output: The dictionary for Book B ({"title": "Book B", "price": 45})

pythonbooks = [
    {"title": "Book A", "price": 25},
    {"title": "Book B", "price": 45},
    {"title": "Book C", "price": 15},
    {"title": "Book D", "price": 50}
]

second = list(sorted(pythonbooks, key= lambda x: x["price"],reverse=True))
# print(second)
print(second[1])







