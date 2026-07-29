""""
np.insert (array,index,value,asix=None)
"""

import numpy as np

arr = np.array([10,20,30,40,50,60,70])
#print(arr)
new = np.insert(arr,2,100)
#print(new)

#2d array
array = np.array([[1,2],[3,4]])
newarr = np.insert(array,2,[5,6],axis = 0)
print (newarr)