# for i in range(1,5):
#     for j in range (0,i):
#         print("*",end=" ")
#     print(" ")    


# n=1 
# for i in range(1,11,2):
#     print("  "*(5-n),"*"*i)
#     n+=1

# n=1 
# for i in range(1,11,2):
#     print("  "*(5-n),"* "*i)
#     n+=1

# n=1 
# for i in range(1,11,2):
#     print(""*(5-n),"* "*i)
#     n+=1


# for i in range (10):
#     if(i==5):
#         break
#     print(i)
# print("End of loop") 
   


# for i in range (6):
#     for j in range(5):
#         print(i,j)
   
# for i in range (1,6):
#     for j in range(1,6):
#         print("*", end=" ")  
#     print()        


# r=5
# for i  in range(1,r+1):
#     for j in range(1,i+1):
#              print("*", end=" ")  
#     print()


# n=5
# for i in range(n,0,-1):
#      for j in range(i):
#           print("*",end=" ")
#      print()     

# n=6
# for i in range (1,6):
#      for j in range(1,i+1):
#           print(j,end=" ")
#      print()     

# n=6 
# for i in range(n,0,-1):
#      for j in range(i):
#           print(j,end=" ")
#      print()     

# n=6 
# for i in range(n,0,-1):
#      for j in range(i,0,-1):
#           print(j,end=" ")
#      print()     
        
# Hollo rectangle pattern
# rows=4
# columns=7
# for i in range(rows):
#     for j in range(columns):
#         if i == 0 or i == rows - 1 or j == 0 or j == columns - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()        
# print()

# row=4 
# col=7
# for i in range(row):
#      for j in range(col):
#           print("*",end=" ")
#      print()     


# n=4
# for i in range (n+1):
#      for j in range((n+1)-i):
#           print("*",end =" ")
#      print()       

# n=6
# for i in range (1,n):
#      for j in range(1,i):
#           print(j,end =" ")
#      print() 


# for i in range(1,n+1):
#      for j in range(1,(n+1)-i):
#           print(j,end=" ")
#      print()     


# n=5
# for i in range(1,n):
#      for j in range(1,2*n-1,2):
#           print(j,end=" ")
#      print()
# print()


# n=6
# for i in range(1,n):
#      a=1
#      for j in range(1,i):
#           print(a,end=" ")
#           a=a+2
#      print()
# print()

# rows = 5
# for i in range(rows):
#     for j in range(i + 1):
         
#         print(chr(65 + j), end=" ")
#     print() 

# rows = 5
# for i in range(rows):
#     for j in range(i + 1):
         
#         print(chr(65 + j), end=" ")
#     print() 

#  Pyramid  pattern
row =5
for i in range(1, row + 1):
    print(" " * (row - i), end="")
    print("* " * i)

print()

# Inverted Pyramid    
for i in range(row, 0, -1):
    print(" " * (row - i), end="")
    print("* " * i)
print()
print()

# print a diamond pattern
row =5
for i in range(1, row + 1):
    print(" " * (row - i), end="")
    print("* " * i)
for i in range(row, 0, -1):
    print(" " * (row - i), end="")
    print("* " * i)

print()
# addition Symbol pattern
for i in range(1,6):
     for j in range(1,6):
          if i ==3 or j==3:
               print("*",end=" ")
          else:
               print(" ",end=" ")
     print()   

  
print()
# Print x pattern 

n=6
for i in range(1,6):
     for j in range(1,6):
          if i == j or j== n-i: # or i+j == n+1
               print("*",end=" ")
          else:
               print(" ",end=" ")
     print()
print()
# Print Floyd's Triangle

n=5
a=1
for i in range(n):
     for j in range(i):
          print(a,end=" ")
          a+=1
     print()     

n=5
a=1
for i in range(n):
     for j in range(i):
          print(a,end=" ")
          a+=2
     print()     
   
# Binary digit triangle or 0,1 triangle
print()
n=5
a
for i in range(n):
      if( i %2!=0) :
               a=1
      else:
             a=0
      for j in range(i):
           print(a,end=" ")
           if(a==0):
                a=1
           else: 
                a=0;
      print()     

print()

n=5
for i in range(n):
     for j in range(i+1):
          if (i+j)%2 == 0  :
               print("1",end=" ")
          else:
               print("0",end=" ")
     print()  

# Print a hollow pyramid 
print()  

rows = 5

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    if i == 1 or i == rows:
        print("* " * i)
    else:
        print("*", end="")
        print(" " * (2 * i - 3), end="")
        print("*")
print()

#	Print an hourglass pattern using stars. 
print()
print()

rows = 5
for i in range(rows, 0, -1):
    print(" " * (rows - i), end="")
    print("* " * i)
# print()

for i in range(2, rows + 1):
    print(" " * (rows - i), end="")
    print("* " * i)
print()

# Print the reverse number triangle
rows = 5

for i in range(rows, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print()
# 14.	Print Pascal's Triangle (first 5 rows). 
rows = 5
for i in range(rows):
    print(" " * (rows - i - 1), end="")
    val = 1
    for j in range(0, i + 1):
        print(val, end=" ")
        val = val * (i - j) // (j + 1)
    print()
print()

# 15.	Print the pattern. 
# 1
# 22
# 333
# 4444
# 55555

rows = 5
for i in range(1, rows + 1):
    print(str(i) * i)
print()


# 16.	Print the pattern. 
# 54321
# 5432
# 543
# 54
# 5
rows = 5

for i in range(1, rows + 1):
    for j in range(5, i - 1, -1):
        print(j, end="")
    print()
print()
# Print the palindrome number pyramid. 
#     1
#    121
#   12321
#  1234321
rows = 4

for i in range(1, rows + 1):
  
    print(" " * (rows - i), end="")
    
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
        
    print()
print()

# 19.	Print the pattern. 
# 5
# 45
# 345
# 2345
# 12345
rows = 5
for i in range(rows, 0, -1):
    for j in range(i, rows + 1):
        print(j, end="")
    print()
print()

# 20.	Print the multiplication table in triangle form. 
# 1
# 2 4
# 3 6 9
# 4 8 12 16
rows = 4
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(i * j, end=" ")
    print()
print()
# Print stars on odd rows and numbers on even rows. 
# *
# 22
# ***
# 4444
# *****
print()
rows = 5
for i in range(1, rows + 1):
    if i % 2 != 0:
        print("*" * i)
    else:
        print(str(i) * i)
print()

# 23.	Print a chessboard pattern using * and #. 
# *#*#*
# #*#*#
# *#*#*
# #*#*#

rows = 4
cols = 5
for i in range(rows):
    for j in range(cols):
        # If the sum of row and column index is even, print *
        if (i + j) % 2 == 0:
            print("*", end="")
        else:
            print("#", end="")
    print()
print()
 # Print a pattern where the border contains * and the inside contains row numbers.
 
rows = 5
cols = 5
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        
        if i == 1 or i == rows or j == 1 or j == cols:
            print("*", end=" ")
        else:
            print(i, end=" ")
    print()
print()


# Print Fibonacci numbers in triangle form. 
# 0
# 1 1
# 2 3 5
# 8 13 21 34
rows = 4

# Initialize the first two numbers of the Fibonacci sequence
a, b = 0, 1

for i in range(1, rows + 1):
    for j in range(i):
        print(a, end=" ")
        a, b = b, a + b
    print()
print()    


# 28.	Print a triangle where each position is: 
# •	* if (row + column) is even 
# •	# otherwise 
rows = 4

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        if (i + j) % 2 == 0:
            print("*", end="")
        else:
            print("#", end="")
    print()
print()

# 29.	Print the pattern using conditions. 
# A
# BB
# CCC
# DDDD
# EEEEE
rows = 5

for i in range(1, rows + 1):
    char = chr(64 + i)
    print(char * i)


# 30.	Print a hollow numbered pyramid. 
#     1
#    2 2
#   3   3
#  4     4
# 555555555
rows = 5

for i in range(1, rows + 1):
    print(" " * (rows - i), end="")
    if i == 1:
        print("1")
    elif i == rows:
        print(str(i) * (2 * rows - 1))
    else:
        print(str(i), end="")
        print(" " * (2 * i - 3), end="")
        print(str(i))

# 
# 26. Print prime numbers in a triangle
