import os
# # File handling 
# # adj =["red", "green","blue"]

# f=open("demofile.txt","rt")

# print(f.read())
# print(f.read(5)) # specific text reading
# # print(f.readline())
# # print(f.readlines())
# f.close()

# with open("demo.txt")as f:
#     print(f.read())

# # with open("demo.txt")as f:
# #     print(f.read())

# # create a file 
# with open("file.txt","w")as  f:

#     f.write("This file new ")
#     # print(f.read())

with open("file.txt", "w+") as f:
    f.write("This file is new ")
    f.seek(0)  
    print(f.read())
    f.seek(0)

with open("file.txt","a")as f:
    f.write("we add new content in this file ")
    

with open("new_file.txt","x")as f:
    f.write("This file is created by x create file module")
    print("File created ...")
   

rd = open("new_file.txt")
print(rd.read())
   

os.remove("newfile")

# os.rmdir("myfolder")


