#np.isnan(array)
import numpy as np

arr = np.array([1,2,np.nan,4,np.nan,6])

print(np.isnan(arr))
print(np.nan == np.nan)

#np.nan_to_num(array,nan = value) default - 0
#np.isinf(array) 10^1000
#1/10
arr = np.array([1,2,np.inf,4,-np.inf,6])
print(np.isinf(arr))