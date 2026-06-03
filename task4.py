import numpy as np

a = np.array([1,2,3])
b = np.array([4,5,6])
# from here we will know numpy performs operations element by element
print("Addition =", a+b)
print("Subtraction =", a-b)
print("Multiplication =", a*b)
print("Division =", a/b)

print("Power of 3 =", a**3)
print("Square =", a**2)

print("Mean =", np.mean(a))
print("Mean =", np.mean(b))