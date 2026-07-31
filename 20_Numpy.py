# Numpy  library  
import numpy as np

#creating arrays
# 1d array
arr =np.array([1,2,3,4,5])
print(arr)

# 2d array

arr= np.array([
    [1,2,3],
    [4,5,6]
])

print(arr)

print(arr.shape)
print(arr.ndim)
print(arr.size)
print(arr.dtype)
np.zeros((2,3))
np.ones((2,3))

# mean mode median 
print(np.std(arr))


#1
arr = np.array([1,2,3,4,5])

#2
list_ = [10,20,30,40,50]
array_list = np.array(list_)
print(array_list)
print(array_list.dtype)

#3
zeros =np.zeros(6)
grid = zeros.reshape(3,2)
print(grid)
#4
spaced = np.linspace(0,10,5)
print(spaced)

#5
arr = np.array([10, 20, 30, 40, 50])
print(arr[2]) 
print(arr[1:4]) 

Two_arr =np.array( [[1,2], [3,4]])
print(Two_arr[1,1]),


a = np.array([1, 2, 3]) and b = np.array([4, 5, 6])