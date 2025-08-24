import numpy as np

arr = np.array([1.1,2.1,3.1])

newarr = arr.astype(int)

print(newarr)
print(newarr.dtype)

#convert int datatype into bool
arr = np.array([1,2,-2])

newarr = arr.astype(bool)

print(newarr)
print(newarr.dtype)
