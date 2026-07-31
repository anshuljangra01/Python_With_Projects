import sys
def countdown(n):
    if n<=0:
        print("done")
    else:
        print(n)
        countdown(n-1)
countdown(5)            

# fadctorial with the help of recursion

def fact(n):
    if n==0 or n==1:
       return 1
    else:
        return n*fact(n-1)
    
print(fact(5))



# fibonacchi sequence with the help of recursion

# how to check 
sys.setrecursionlimit(100)
print(sys.getrecursionlimit())