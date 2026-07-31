# while loop 
i=1
while i<6:
    print(i)
    if i==3:
        break
    i+=1

i=1
while i<6:
    i+=1
    print(i)
    if i==3:
        continue
    print(i)


i=1
while i<6:
    print(i)

    i+=1
else:
    print("I is no longer less than 6")    

# for loop 
fruit =["apple","banana","Cherry"]
for x in fruit:
    print(x)

for x in "Banana":
    print(x) 

for x in "Banana":
    print(x) 

fruit =["apple","banana","Cherry"]
for x in fruit:
    print(x)
    if x=="banana":
        break
    print(x)

# range(start,stop,step)
x= range(10)

print(x)
print(list(x))

x= range(3,10)

print(x)
print(list(x))

x= range(3,10,2)
print(x)
print(list(x))

# using range 
for x in range(10):
    print(x)

# sliceing 
r =range(10)
print(r[2])
print(r[:3])

#  membership testing 
r =range(10)
print
print(r[2])
print(r[:3])

  