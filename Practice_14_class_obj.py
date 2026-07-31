class myclass:
    x=12
print(myclass)

obj= myclass()
print(obj.x)

class main_Class:
    name= "Jai"
    rollno= 3
    course = "Data Analytics"


obj= main_Class()
obj2= main_Class()
obj3=main_Class()

print(obj.name)
print(obj2.rollno)
print(obj3.course)
print(obj2)


class demo:
    pass

print(demo)

# del obj2 ,obj3
# print(obj2,obj3)


# init 
# class per:
#     pass

# p1 =per()
# p1.name= "jai"
# p1.age =23

# print(p1.name)


class person1:
    def __init__(self,name,age=21):
        self.name =name
        self.age =age
p1 = person1("Rajeev")
p2=person1("Aman",24)

print(p1.name,p1.age) 
print(p2.name,p2.age) 


# multipe class parameter 
class person:
    def __init__(self,name,age,city,country):
        self.name =name
        self.age =age
        self.city= city
        self.country= country

p1 =person("Jai",22,"Rohtak","India")
p2 = person("Ashwani",23,"Paris","France")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)


print(p1.name ,p1.age, p1.city, p1.country)
print(p2.name ,p2.age, p2.city, p2.country)



