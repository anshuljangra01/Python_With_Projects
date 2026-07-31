# local scope
# def fun():
#     x=300
#     print(x)
# fun()

def my_fun():
    x=300
    def inner():
        print(x)
    inner()
my_fun()    

# global scope
x=300
def my_fun():
    print(x)
my_fun()

print(x)

# naming variable
x=300
def fun():
    x=200
    print(x)
fun()
print (x)   

# global Key word: 
def my_fun():
    global x
    x=300
my_fun()
print(x)    

# LEGB rule 
x="Global"
def outer():
    x="Enclosing"
    def inner():
     x="local"
     print("Inner:",x)
    inner()
    print("outer:" ,x)

outer()
print("Global: ",x)        
