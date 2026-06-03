import numpy as np

a = np.array([
    [11,22,33],
    [44,55,66],
    [77,88,99]
])

print("First column:")
print(a[:,0]) #for all rows and first column

print("Last row:")
print(a[2,:]) #for third row and and all columns

print("Required sub-array:")
print(a[:2,1:]) #upto 2nd row and 2nd column onwards
