# simple or ragular function
def add(a,b):
    return a+b 
print(add(10,20))

# lambda function creation
add = lambda a,b : a+b
print(add(10,20))

square =lambda x: x*x
print(square(8))

even =lambda x:x%2==0
print(even(10))
print(even(7))


# map in lambda
num=[1,2,3,4,5]
even = list(map(lambda x:x%2==0, num))

print(even)

# filter
num=[1,2,3,4,5]
even = list(filter(lambda x:x%2==0, num))

print(even)

# sort
names=["ali","jora","zara","jai"]
sorted_name=sorted(names,key=lambda x:len(x))
print(sorted_name)