t1=(10,20,30)
t2=("apple","mang0")
t3=(1,"python",5.4)
print(t1)
print(t2)
print(t3)

# accessing element

color=("red","Green")
print(color[0])
print(color[1])

print(t1[1:2])
print(t1[:2])
print(t1[::-1])

fruit=["apple","Mango","Banana"]

# method1
# count
t=(1,2,3,4,5,2,2)
print(t.count(2))
# index
print(t.index(2))

lst=list(t)

lst.append(40)

t=tuple(lst)
print(t)
# *********** Creating a set
number={1,2,3,4}
fruits={"apple","Mango","Banana"}
mixed={1,"manfo",3.4}
print(number)
print(fruits)
print(mixed)

# Member ship

print("apple" in fruit)
print("grapes"  not in fruit)


# add()

s={1,2,3,4}
s.add(5)
print(s)

# add  Multiple element

s.update([6,7,8,9])
print(s)

# Remove()

s.remove(2)
print(s)

# pop()
 
s.pop()
print(s)

# clear()

s.clear()
print(s)

# set operation

# Union

a={1,2,3,4}
b={3,4,5}
print(a|b)

# intersection

print( a & b)

# Creating a dictionary
student={
    "name": "anshul",
    "age": 22,
    "marks":89
}

print(student)
print(student["name"])

# get method
print(student.get("marks"))
print(student["marks"])

student["city"]="Rohtak"
print(student)

# update value
student["age"]=21
print(student)

# removing data
# pop Remove by key
print("Removing element by different methods \n")
student.pop("marks")
print(student)

# del key word
del student  ["city"]
print(student)

# clear
student.clear()
print(student)

# length

print(len(student))

# in , not in 
student={
    "name": "anshul",
    "age": 22,
    "marks":89
}
print("name" in student)
print("salary" not in student)

print(student.keys())
print(student.values())
print(student.items())
student.update({
    "age":22,
    "marks":98

})
print(student)

# nested Dictionary
# dict in dict

students={
    "name": "Aman",
    "marks": {
        "math":78,
        "science":90
    }
}
print(students)

# Access
print(students["marks"]["science"])