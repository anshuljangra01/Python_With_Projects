
# # 2nd calculator 


# def add(n1, n2, n3):
#     return n1 + n2 + n3

# def subtract(n1, n2):
#     return n1 - n2

# def multiply(n1, n2, n3):
#     return n1 * n2 * n3

# def divide(n1, n2):
#     if n2 == 0:
#         return "Error! Division by zero."
#     return n1 / n2

# def modulo(n1, n2):
#     return n1 % n2

# while True:
#     print("\nOperations: add, sub, mul, div, mod, exit")
#     operation = input("Choose operation: ")

#     if operation == "exit":
#         print("Come Again...")
#         break

#     if operation == "div" or operation == "mod":
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
        
#         if operation == "div":
#             print("Result:", divide(num1, num2))
#         elif operation == "mod":
#             print("Result:", modulo(num1, num2))

#     elif operation == "add" or operation == "sub" or operation == "mul":
#         count = input("How many numbers? (2 or 3): ")
        
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
        
#         if count == "3":
#             num3 = float(input("Enter third number: "))
#         else:
#             num3 = 0  
#         if operation == "add":
#             print("Result:", add(num1, num2, num3))
#         elif operation == "sub":
           
#             if count == "3":
#                 print("Result:", subtract(num1, num2) - num3)
#             else:
#                 print("Result:", subtract(num1, num2))
#         elif operation == "mul":
#             if count != "3":
#                 num3 = 1
#             print("Result:", multiply(num1, num2, num3))
            
#     else:
#         print("Invalid choice, try again.")



# own

# def add(n1, n2, n3):
#     return n1 + n2 + n3

# def sub(n1, n2):
#     return n1 - n2

# def mult(n1, n2, n3):
#     return n1 * n2 * n3

# def div(n1, n2):
#     if n2 == 0:
#         return "Error! Division by zero."
#     return n1 / n2

# def mod(n1, n2):
#     return n1 % n2

# # def count():
# #     count_num = input("How many nubmers 2 or 3?: ")
# #     return count_num

# while True:
#     print("Operation: \n add , sub , mul , div , mod , exit ")
#     operation = input("Choose Operation: ")
#     if operation.lower() == 'exit':
#         print("Ending calculator......")
#         break
    
# # add module    
#     if operation.lower() == 'add':
#         count= int(input("How many nubmers 2 or 3?:"))
#         num1 = float(input("Enter First nubmer: "))
#         num2 = float(input("Enter Second nubmer: "))
#         if count == 3:
#            num3=float(input("Enter thrid number: "))
#            print ("RESULT: ",add(num1,num2,num3))
#         else:
#             num3 = 0
#             print("RESULT FOR 2 NUMBER SUM IS :",add(num1,num2,num3))

# # Difference module
#     if operation.lower() == 'sub':
#         count= int(input("How many nubmers 2 or 3?:"))
#         num1 = float(input("Enter First nubmer: "))
#         num2 = float(input("Enter Second nubmer: "))
#         if count == 3:
#            num3=float(input("Enter thrid number: "))
#            print ("RESULT: ",sub(num1,num2)-num3)
#         else:
#             num3 = 0
#             print("RESULT FOR 2 NUMBER DIFFERENCE IS :",sub(num1,num2))

# # Product module   
#     if operation.lower() == 'mul':
#         count= int(input("How many nubmers 2 or 3?:"))
#         num1 = float(input("Enter First nubmer: "))
#         num2 = float(input("Enter Second nubmer: "))
#         if count == 3:
#            num3=float(input("Enter thrid number: "))
#            print ("RESULT: ",mult(num1,num2,num3))
#         else:
#             num3 = 1
#             print("RESULT FOR 2 NUMBER PRODUCT IS :",mult(num1,num2,num3))

# # div module

#     if operation.lower() == 'div':
#         num1 = float(input("Enter First nubmer: "))
#         num2 = float(input("Enter Second nubmer: "))
#         print("Division result: ",div(num1,num2))
    
# # modulous module     
#     if operation.lower() == 'mod':
#         num1 = float(input("Enter First nubmer: "))
#         num2 = float(input("Enter Second nubmer: "))
#         print("Division result: ",mod(num1,num2))

#     else:
#         print("Invalid Operator ...... Try Again...")

     
    
# conversion meter 
          
def farh(f):
    return (f-32)*5/9

def cel(c):
    return (c*9/5)+32

def kg(k):
    return (k * 2.20462)

def lbs(lb):
    return (lb/ 2.20462)

def km(k):
    return km*1000

def meter(m):
    return m/1000

while True:
    print("Operation: \n farh_to_cel , cel_to_farh , kg_to_labs , lbs_to_kg , km_to_m , m_to_km exit ")
    operation = input("Choose Operation: ") 
    if operation.lower() == 'exit':
        print("Ending conversion cal......")
        break

    elif operation.lower() == 'farh_to_cel':
        num1 =float(input("Enter the temperatur in fahrenheit: "))
        print("The conversion is : ",farh(num1))

    elif operation.lower()== 'cel_to_farh':
        num1 = float(input("Enter the temperature in celsius: "))
        print("The converison result is :",cel(num1))

    elif operation.lower() == 'kg_to_lbs':
        num1 = float(input("Enter the weight in kg: "))
        print("The converison result is :",kg(num1))    
    
    elif operation.lower() == 'lbs_to_kg':
        num1 = float(input("Enter the weight in kg: "))
        print("The converison result is :",lbs(num1)) 
    
    elif operation.lower() == 'km_to_m':
        num1 = float(input("Enter the weight in kg: "))
        print("The converison result is :",km(num1)) 
    
    elif operation.lower() == 'm_to_km':
        num1 = float(input("Enter the weight in kg: "))
        print("The converison result is :",meter(num1)) 
    
    else:
        print("Enter the valid Operation.........")

    
    