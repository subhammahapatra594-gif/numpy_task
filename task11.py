import numpy as np

a = np.array([1,2,3])   

print(a[:,1])  
#output display error


# A 1D array cannot be sliced using: a[:,1]
#because a 1D array has only one axis (one dimension). 
#The expression a[:,1] tries to access both rows and columns, which only exist in a 2D array.
