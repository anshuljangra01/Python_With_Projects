# ******************STRING (10 Questions)
# Q1 Create a string and print its length.
str1=" Python Programming "
print(len(str1))

# Q2 Print the first and last character of a string.
print(str1[0:1],str1[17:])

# Q3 Convert a string to uppercase.
print("sting is in Upper case ",str1.isupper())
print(str1.upper())

# Q4 Convert a string to lowercase.
print("sting is in Upper case ",str1.islower())
print(str1.lower())

# Q5 Count how many times a character appears in a string.
print(str1.count("m"))

# Q6 Replace a word in a sentence with another word.
print(str1.replace("Programming", "is best Language"))
# Q7 Reverse a string using slicing.
print(str1[::-1])
# Q8 Extract only the first 5 characters from a string.
print(str1[0:6])

# Q9 Join first name and last name into a full name.
first_name= "Aman"
last_name= "Bhardawaj"

# Q10  Remove leading and trailing spaces from a string.
print(str1.strip())

#********************* LIST (10 Questions)
# Q1 Create a list of 5 numbers and print the third element.
l1 = [10, 20, 30, 40, 50]
print("Third element is:", l1[2])

# Q2 Add a new element at the end of a list.
l1.append(60)
print(l1)

# Q3 Insert an element at index 2.
l1.insert(1,15)
print(l1)

# Q4 Remove the last element from a list.
l1.pop()
print(l1)

# Q5 Find the length of a list.
print(len(l1))

# Q6 Print the largest element using a built-in function.
largest=max(l1)
print("The largest number in the list is :",largest)

# Q7 Print the smallest element using a built-in function.
small=min(l1)
print("The smallest number in the list is :",small)

# Q8 Reverse a list.
l1.reverse()
print(l1)

# Q9 Sort a list in ascending order.
l1.sort()
print(l1)
# Q10 Combine two lists into one list.
l2=[60,70,80]
l3=l1+l2
print(l3)

# ************************TUPLE (10 Questions)
# Q1 Create a tuple and print its length.
tup1=(1,2,3,4,5)
print(len(tup1))

# Q2 Print the first element of a tuple.
print(tup1[0])

# Q3 Print the last element of a tuple.
print(tup1[-1])

# Q4 Count occurrences of a value in a tuple.
tuple2= (1,2,2,3,2,6,2,4,5)
print(tuple2.count(2))

# Q5 Find the index of an element.
print(tuple2.index(5))

# Q6 Concatenate two tuples.
concat=tup1+tuple2
print(concat)

# Q7 Create a tuple with mixed data types.
tuple3=(1,2,"Anshul",9.5,True)
print(tuple3)

# Q8 Extract elements from index 2 to 5.
print(tuple2[2:6])
# Q9 Convert a tuple into a list.
list1= list(tuple3)
print(list1)
# Q10 Find maximum and minimum values in a tuple.
maximum=max(tuple2)
minimum=min(tuple2)
print(maximum)
print(minimum)

# ***********************SET (10 Questions)
# Q1 Create a set and print it.
set1={"apple", "banana", "cherry", "apple",1,2}
print(set1)

# Q2 Add a new element to a set.
set1.add("mango")
print(set1)
# Q3 Remove an element from a set.
set1.pop()
print(set1)
# Q4 Find the number of elements in a set.
print(len(set1))
# Q5 Combine two sets using union.
set2={1,2,3,4,5,"apple"}

print(set1 | set2)

# Q6 Find common elements between two sets.
print(set1 & set2)

# Q7 Find elements present in first set but not in second.
print(set1 - set2)
# Q8 Find symmetric difference of two sets.

# Q9 Clear all elements from a set.
set2.clear()
print(set2)
# Q10 Convert a list containing duplicates into a set.
lsit2=[10,20,10,30,20,30,40,10,40]
print(lsit2)
into_set=set(lsit2)
print(into_set)


#**************** DICTIONARY (10 Questions)
# Q1 Create a dictionary containing name, age, and city.
dict1={
    "name": "Anshul",
    "age" : 22,
    "state": "Haryana"

}

# Q2 Print the value of a specific key.
print(dict1["state"])
print(dict1)
# Q3 Add a new key-value pair.
dict1["phone_no"]=1234567890
print(dict1)
# Q4 Update an existing value.
dict1.update({
    "name":"Aman"
})
print(dict1)
# Q5 Print all keys.
print(dict1.keys())
# Q6 Print all values.
print(dict1.values())
# Q7 Print all key-value pairs.
print(dict1.items())
# Q8 Remove a key from a dictionary.
dict1.pop("phone_no")
print(dict1)
# Q9 Find the number of key-value pairs.
print(len(dict1))

# Q10 Create a dictionary from two separate lists:
# keys = ["name", "age", "city"]
# values = ["Ali", 20, "Lahore"]

keys = ["name", "age", "city"]
values = ["Ali", 20, "Lahore"]

Main_dict = dict(zip(keys, values))

print("Created Dictionary:", Main_dict)


#******************** Bonus Challenge (Mixed)

# Convert a string into a list of words.
str2="Pyhton programming"
lst1=str2.split()
print(lst1)
# Convert a list into a tuple.
lst2=[1,2,3,4]
tuple4=tuple(lst2)
print(tuple4)
print(" ")
# Convert a tuple into a set.
tuple5=(1,2,3,5,4)
set3=set(tuple5)
print(set3)
# Convert a set into a list.
# fruits={"apple","mango","cherry","Dragonfruit"}
set4={1,2,3.5,"Name"}
lst3=list(set4)
print(lst3)

# Create a dictionary using a list of tuples.
tpl =("name","state","age")
tpl2=("Aman","Haryana",22)
dict2=dict(zip(tpl,tpl2))
print(dict2)

details= [("brand", "Ford"), ("model", "Mustang"), ("year", 2025)]
car = dict(details)
print("Created Dictionary:", car)

# Merge two dictionaries.
megerd_dict= car | dict2
print(megerd_dict)

# Find unique characters in a string using a set.

text = "programming"
unique_chars = set(text)
print("1. Unique characters in string:", unique_chars)

# Store student details in a dictionary containing a list.
student_records = {
    "Rajeev": [20, "A", "Computer Science"],
    "Sameer": [21, "A+", "Data Science"],
    "Aman": [19, "B", "Mathematics"]
}
print("\nStudent Dictionary:", student_records)
print("Rajeev's Details:", student_records["Rajeev"])

# Create a list from dictionary keys.
details = {"brand": "Ford", "model": "Mustang", "year": 1964}
keys_list = list(details.keys())
print( keys_list)
# Create a tuple from dictionary values
values_tupple= tuple(details.values())
print(values_tupple)