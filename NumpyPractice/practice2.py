import numpy as np

# Scalar arithmetic
radii = np.array([1,2,3])

print(radii+1)
print(radii-2)
print(radii*3)
print(radii/4)
print(radii ** 5)

# Vectorized math funcs
array2= np.array([1.01, 2.5, 3.99])

print(np.sqrt(array2))
print(np.round(array2))        # also can use .floor() or .ciel()

# Area of cicle
AreaOfCircle = np.pi * (radii ** 2)

print("Area of circle:", AreaOfCircle)

# Element-wise arithmetic
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
print(arr1+arr2)
print(arr1-arr2)
print(arr1*arr2)
print(arr1/arr2)
print(arr1**arr2)

# comparison operators

scores = np.array([91,55, 100, 73,82, 64])
print(scores == 100)
print(scores >= 60)
print(scores < 60)

# if any one has scored less than 60 it'll get 0
scores[scores < 60] = 0
print(scores)