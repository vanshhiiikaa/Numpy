#one dimensional array
import numpy as np
#marks = [22,76,98,78,90]
#array1d = np.array(marks)
#print(array1d)

#two dimensional array or multi-dimensional
#array2d = np.array([[34,67,98],
#                    [65,77,24],
#                    [98,98,56]])
#print(array2d)

#with default values
#matrix = np.zeros([3])
#print(matrix)

#ones (shape)
onesarray = np.ones((2,3))
#print(onesarray)

#full (shape,value)
fullarray = np.full((2,2),7)
#print(fullarray)

#creating sequences of numbers in numpy
#arange()
#arange(start,stop,step)
arr = np.arange(1,10,2)
#print(arr)

#creating identity matrices
#eye(size)
identity_matrix = np.eye(10)
print(identity_matrix)

