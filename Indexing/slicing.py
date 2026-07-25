"""
slicing
array[start:stop:step]
arr[start:end], start to end -1
negative step, -1 reverse

"""
import numpy as np

arr = np.array([10,20,30,40,50,60,70])
print(arr[1:5]) #index 1 to 4
print(arr[:4]) #index 0 to 3
print(arr[::2]) #pickes every second element
print(arr[::-1])

#fancy indexing
print(arr[[1, 6]])

#filtering data
print(arr[arr > 25])

#reshaping and manipulating
"""
reshape(rows,columns) specify new shapes
if dimension matches
"""
arrayy = np.array([1,2,3,4,5,6])
reshaped = arrayy.reshape(2,3)
print(reshaped)

