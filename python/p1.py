#python libraries

#NumPy
#lib used for numerical calculations and scientific computing

# 1D array
# multidimentional array
# mathematical operations
# statistical operations
# linear algebra
# fast calculations

import numpy as np

# a=[10,20,30]
# b=np.array(a)
# print(b)

# c=[1,2,3]
# b=np.array(c)
# print(c)


#types of array

#1) 1D-array - contains elements in a single row 

a=np.array([10,20,30,40])
print(a)
print(a.ndim)  #ndim returns the number of dimensions

#2) 2D-array - contains elements in rows and columns

a=np.array([[10,20,30],
           [40,50,60]])
print(a)
print(a.ndim)
print(a.shape)

#2) 3D-array - collection of 2D array

a=np.array([
    [[1,2],[3,4],
     [5,6],[7,8]]
    
])
print(a)
print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.itemsize)