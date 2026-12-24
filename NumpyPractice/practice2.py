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

aggArr = np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(np.sum(aggArr))
print(np.mean(aggArr))
print(np.std(aggArr))    # standard deviation
print(np.var(aggArr))    # variant = square of standard deviation
print(np.min(aggArr))
print(np.max(aggArr))
print(np.argmin(aggArr)) # position of the minimum value
print(np.argmax(aggArr)) # position of the minimum value


# Filtering

ages = np.array([[21,17,19,20,16,30,18,65],
                 [39,22,15,99,18,19,20,21]])


teenagers = ages[ages<18]
print(teenagers)
adults = ages[(ages>=18) & (ages < 65)]
print(adults)
seniors = ages[ages>=65]
print(seniors)
evens = ages[ages%2 ==0]
print(evens)

# where function keeps the original shape of the array but it's lot slower as compare to boolean indexing
# so only use the where function if u really need to peserve the shape of an array
ages2 = np.where(ages >= 18, ages, np.nan) # whose age is greater than or equal to 18 show them otherwise put 'nan' in their place
print(ages2)

print(ages)



# Random no. 
rng = np.random.default_rng()

print(rng.integers(1,7)) # till 1 to 6 print the random no.
print(rng.integers(low=1,high=101, size=3)) # print 3 random numbers from 1 to 100


# to shuffle an array
arrr = np.array([1,2,3,4,5])
rng.shuffle(arrr)
print(arrr)

fruits = np.array([
    "apple","orange", "banana", "coconut", "pineapple"
])

fruit = rng.choice(fruits,size=2)
print(fruit)