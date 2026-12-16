import numpy as np

#array creation
a=np.array([10,20,30])
print(a)

#creates an array filled with zeros
a=np.zeros((1,2,3))
print(a)


#np.ones() – creates an array filled with ones
a=np.ones((1,2,3))
print(a)

#np.arange() – creates an array with a range of values
a=np.arange(1,10,2)
print(a)

#np.linspace() – creates evenly spaced values
a=np.linspace(1,10,5)
print(a)

#np.eye() – creates an identity matrix
a=np.eye(2)
print(a)