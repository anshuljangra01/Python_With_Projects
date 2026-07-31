# Create a tuple of 5 numbers.
tpl=(1,2,3,4,5)
print(tpl)

# Access the first and last element.
print(tpl[0:5:4])

# Slice a tuple to get middle elements.
print(tpl[2:3])
# Check whether 50 exists in a tuple.
print(50 in  tpl)
# Count how many times 2 appears in (1,2,2,3,2).
t=(1,2,2,3,2)
print(t.count(2))

# Convert a tuple into a list and add one element.
ls =list(tpl)
ls.append(6)

tpl=tuple(ls)
print(tpl)


# Create a set of 5 numbers.
st={1,2,3,4,5}
print(st)

# Create a set with duplicate values and print it.
dplt={1,2,3,3,4,4}
print(dplt) # It remove duplicate value automatically

# Add one element to a set.
st.add(7)
print(st)

# Add multiple elements to a set.
st.update([8,9,10])
print(st)

# Remove one element using remove().
st.remove(7)
print(st
      )
# Intermediate
# Remove an element using discard().
st.discard(9)
# st.remove(9) 
print(st)

# Find the length of a set.
length=len(st)
print(length)

# Perform union of two sets.
a={1,2,3,4}
b={3,4,5,6,7,8}
print(a | b)

# Perform intersection of two sets.
print(a & b)

# Find the difference between two sets
print(a - b)
print(b - a)


# Create a dictionary with 3 key-value pairs.
student={
    "name":"Jai",
    "age": 22,
    "marks": 90,
    "cource": "python",
    "Duration": 60
}
print(student)

# Access any two values using keys.
print(student["cource"])
print(student["Duration"])

# Add a new key-value pair.

student["city"]="Jind"
print(student)

# Intermediate
# Update the value of an existing key.
student.update({
    "marks": 98,
    "city":"Grugram"
})
print(student)

# Remove a key using pop().
student.pop("marks")
print(student)

# Find the length of a dictionary.
print(len(student))
