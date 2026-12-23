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


# BROADCASTING

# for broadcasting either the last element (NO. OF COLUMNS) of both sizes should match or one of them has 1 
# 1
array1 = np.array([[1,2,3,4]])
array2 = np.array([[1],[2],[3],[4]])
print(np.shape(array1)) # (1,4)
print(np.shape(array2)) # (4,1)
print(array1 * array2)

# 2
array3 = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]])
array4 = np.array([[1],[2],[3],[4]])
print(np.shape(array3)) # (4,4)
print(np.shape(array4)) # (4,1)
print(array1 * array2)

# 3
array5= np.array([[1,2,3,4,5,6,7,8,9,10]])
array6=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(np.shape(array5)) # (1,10)
print(np.shape(array6)) # (10,1)
print(array5 * array6)


# Aggregate Functions = summerize data and typically return a single value

aggArr - np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(np.sum(array))
print(np.mean(array))
print(np.std(array))    # standard deviation
print(np.var(array))    # variant = square of standard deviation
print(np.min(array))
print(np.max(array))
print(np.argmin(array)) # position of the minimum value
print(np.argmax(array)) # position of the minimum value


