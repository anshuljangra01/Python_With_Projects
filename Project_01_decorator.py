import time
# Build a mini project using decorators where:
# One decorator checks authentication (is_logged_in=True).
# One decorator logs the function call.
# The function accepts *args and **kwargs.
# Use loops, conditions, and operators inside the function to process the data

# Login Require Decorator

def login_require(func):
    def Check_password(*args,**kwargs):
        username =input("Enter your username: ")
        password =input("Enter your password: ")
        user_info={
            "Anshul": "admin001",
            "Sameer": "executice01",
            "Rajeev": "admin002"
        }

        if username in user_info and user_info[username] == password:
            print(f"username: {username}  and password: {password}  are Match successfully")
            print("Access Granted..........")
            return func(*args,**kwargs)

        else:
            print("Username or password are not match:")
            print("Access Denied.......")
    return Check_password
       
# log activity

def log_activity(func):
    def count_log(*args,**kwargs):
        time_stamp=time.time()
        print(f"Running function: {func.__name__} , time is {time_stamp}")
        result =func(*args,**kwargs)
        return result
    return count_log    

# main Function that process data
@login_require
@log_activity
def process_data(*args,**kwargs):
    
    total =0
    for num in args:
        if num>0:
            total+= num
    print("Data is processing in this fucntion")    
    return total   

output =process_data(10,20,-5,30)
if output is not None:
    print("The sum of all positive nubmers is :",output)

