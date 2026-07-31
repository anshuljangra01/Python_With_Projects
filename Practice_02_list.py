# Create a list of 5 subjects.
l=["Python","java","C++","Ai","ML"]
print(l)

# Print the first  and last element of a list 
print(l[0],l[4])

# Change the 3rd element of a list 
l[2]="Java Script"
print(l)

# find the length of list
print(len(l))

# check whether "Python" exist in a list
print("python " in l)
print("python " not in l)

# Extract first 3 element from a list
print(l[0:3])

# Extract last 3 element from a list
print(l[2:])

#Extract all element except first one
print(l[1:])

#Extract all element except last one
print(l[0:-1])

# Extract element at even indexes
print(l)
print(l[::2])

# Extract element at odd indexes
print(l)
print(l[1::2])

# Reverse a list using slicing
print(l[::-1])

# Copy a list using slicing
copy_list=l[:]
print(l)
print(copy_list)

# Create a list and add 3 elements using append()
marks=[80,88,76]
marks.append([90,89,98]) # marks.append(90) 
print(marks)

# Insert an element at index 2
marks.insert(1,99)
print(marks)

# Extand a list with another list>
name=["Anshul","jai","rajeev","Aman"]
marks.extend(name)
print(marks)

# Sort a list in ascending order
number=[54,34,23,56,98,12]
# number.sort()
# print(number)

# sort a list in desinding order
number.sort(reverse=True)
print(number)

# Reverse a list
number.reverse
print(number)

# remove a specific element from a list 

number.pop(2)
print(number)