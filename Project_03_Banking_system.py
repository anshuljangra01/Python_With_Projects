# Banking system
users={
    "anshul":{"Password":"Anshul@1234", "balance": 8000},
    "rajeev":{"Password":"Rajeev@1234", "balance":12000},
    "sameer":{"Password":"Sameer@1234", "balance": 5000},
    "anurag":{"Password":"Anurag@1234", "balance":15000}
}
def balance(user):
    return users[user]["balance"]

def credit(user,amt):
    users[user]["balance"]+=amt
    return users[user]["balance"]

def debit(user,amt):
    if amt > users[user]["balance"] :

        print("Insufficient Balance!")
        return None
    users [user]["balance"]-=amt
    return users[user]["balance"]


log_in =None

while not log_in:
    user_name =input("Enter Your User_name: ").strip()
    password = input("Enter your password: ").strip()
    print("cheking authentication......")
    
    if user_name in users and users[user_name]["Password"]==password:
    
        print("Accress Granted.......... ")  
        log_in =user_name

    else:
        print("User_name or Password or not match ")
        print("Please enter valid username and password")
        break

print("..............Welcome in Banking system.........")

while True:
     
    print("Operations: Check Balance , Debit , credit , exit ")
    operation = input("Enter operation: ").lower()

    if operation == 'check_balance':
        print("Your balance is :",balance(log_in))

    elif operation == 'credit':
        amount = int(input("Enter the credit amount: "))
        if amount <= 0 :
            print(f"invalid Credit Amount: {amount} Try Again....")

        else:    
            print("Your updated balance is :", credit(log_in,amount))    
    elif operation == 'debit':
        amount = int(input("Enter amount to be debited: "))   
        if amount <=0 :
            print(f"Invalid amount debit amount {amount} Try Again.....") 
        else:
            print("Updated balance is :",debit(log_in,amount)) 
    elif operation == 'exit':
        print("Thank you for using Banking System..")             
        break
    else:          
        print(" Invalid Operation ..... Try Again...  ")
    
