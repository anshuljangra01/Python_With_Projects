# if_else statement
a=33
b=200
if b>a:
    print("B is greater than a")

# Multiple statement in if block
age =20
if age>= 18:
    print("you are adult")
    print("you can vote")

# using variable in condition

is_logged_in=True
if is_logged_in:
    print("welcome back")


# elif statement
score =80

if score>=90:
    print("grade a")
elif score>=80:
    print("grade b")  
elif score>=70:
    print("grade c")
elif score>=60:
    print("grade d")


# day of the week checker:
day=3
if day==1:
    print("monday")
elif day==2:
    print("Tuesday")        
elif day==3:
    print("wednesday")        
elif day==4:
    print("thrusday")        
elif day==5:
    print("friday")        
elif day==6:
    print("saturday")        
elif day==7:
    print("sunday")


# else
a=200
b=33
if b>a:
    print("B is grate thean a")
else:
    print("a is greater than b") 


# example

temp =22
if temp>30:
    print("It's  hot outside")


# Nested if 
x= 41
if x>10:
    print("abput 10")
    if x>20:
        print("and also above 20!")
    else: 
        print("But not above 20")    

age =20
has_license=True
if age>= 18:
    if has_license:
        print("you can drive")
    else:
        print("you need a license")
else: print("you are thoo young to drive")           
