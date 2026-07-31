# Creating a list 
number=[10,20,30,60,40,50]
name=["Anshul","aman"]
mixed=[1,"pyhton",3.5,True]
print(mixed)

# Indexing
fruit=["apple","Mango","Banana"]
print(fruit[0][0])
print(fruit[1])
print(fruit[-1])
print(fruit[1][0])
print(fruit[-1])


fruit[1]= "orrange"

print(fruit)


# len funciton 
print(len(number))

# member function function

# List Slicing
print(number[1:4])
# negative index
print(number[-4:-1])

#step
print(number[::2])

# Method of list 
# append 

fruit.append("Grappes")
print(fruit)

# insert 

fruit.insert(5,"mango")
print(fruit)

# Extend
b=["gavava","Pineapple"]
fruit.extend(b)
print(fruit)

# Sort

number.sort()
print(number)

number.sort(reverse=True)

# sorted


# Reverse 
number.reverse()
print(number)

# pop 
number.pop(1)
print(number)

#index
print(number.index(50))

# count
print(number.count(30))

#********************* Nested  List

marks=[
    [80,70,90], # row 0
    [75,56,67], # row 1
    [98,98,78] # row 2
]

print(marks)