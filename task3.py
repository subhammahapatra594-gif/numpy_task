import numpy as np

arr = np.arange(1,13)  #here you can note that there are 12 elements from 1 to 12.

print(arr.reshape(3,4))  #reshape the arr into 3 rows and 4 columns
print(arr.reshape(2,6))  #reshape the arr into 2 rows and 6 columns
print(arr.reshape(2,3,2)) #reshape into 2 blocks 3 rows and 2 columns
