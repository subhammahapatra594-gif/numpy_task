import numpy as np

a = np.random.randint(1,11,10)  #np.random.randint(start, stop, size)
print("1D Array:")
print(a)

b = np.random.randint(1,10,(3,3))  #here size is same but the result will be in matrix form i.e 2d array
print("2D Array:")
print(b)