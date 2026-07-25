#Shape of an array
import numpy as np

arr2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
#print(arr2d.shape)

#Size of an array
arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])
#print(arr.size)

#ndim 
arrndim1 = np.array([1,2,3])
arrndim2 = np.array([[1,2,3],[4,5,6]])
arrndim3 = np.array([[[1,2],[3,4],[5,6],[7,8]]])

#print(arrndim1.ndim)
#print(arrndim2.ndim)
#print(arrndim3.ndim)

#data type of element
arrtype = np.array([1,2,3])
print(arrtype.dtype)

#data type conversion
arrr = np.array([1.2,2.3,3.4,8.9])
int_arr = arrr.astype(int)
print(int_arr)
