import numpy as np

a = np.array([
    [1,2,3],
    [4,5,6]
])

print("Shape =", a.shape)
print("Size =", a.size)
print("Dimensions =", a.ndim)  #gives dimension of the structure
print("Data Type =", a.dtype)

a = a.astype(float)

print("Changed Data Type =", a.dtype)