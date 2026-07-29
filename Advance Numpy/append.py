import numpy as np
arr = np.array([10,20,30,40,50])
new = np.append(arr,60)
#print(new)
new1 = np.append(arr,[60,70,80,90])
#print(new1)

"""
np.concatenate((array1,array2),axis=0)
axis 0 > vertical stacking
axis 1 > horizontal stacking
"""

import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

new = arr1 + arr2
print(new)    #addition

neww = np.concatenate((arr1,arr2))
print(neww)   #concatenation


"""np.delete(array,index,axis = None)"""

array = np.array([10,20,30,40,50,60])
nnew = np.delete(array,[5])
print(nnew)

array2d = np.array([[1,2],[3,4]])
new2d = np.delete(array2d,[[0]],axis = 0)
print(new2d)