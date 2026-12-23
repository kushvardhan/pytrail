import numpy as np

my_list = [1,2,3,4]
my_list = my_list*2
print(my_list)   # [1,2,3,4,1,2,3,4]

my_list_arr = np.array([1,2,3,4])
my_list_arr= my_list_arr*2
print(type(my_list_arr))    #<class 'numpy.ndarray'>
print(my_list_arr)      # [2 4 6 8]


arr1 = np.array([[['A','B','C'], ['D','E','F'],['G','H','I']],
                 [['J','K','L'], ['M','N','O'],['P','Q','R']],
                 [['S','T','U'], ['V','W','X'],['Y','Z',' ']]
                 ])

print(f"dimension of arr1: ", arr1.ndim)
print(f"shape of arr1: ", arr1.shape)
print(f"Array arr1: \n", arr1)
print(f"Accessing array elements of arr1: ", arr1[0,1,2])       # multi-dimensional indexing is faster than chain indexing(arr1[0][1][2])

word = arr1[0,0,0] + arr1[2,0,0] + arr1[2,0,0]

print(f"Adding elements using string concatenation:", word)


# Slicing

arr2 = np.array([[1,2,3,4], [5,6,7,8],[9,10,11,12],[13,14,15,16]])
print(f"dimension of arr2: ", arr2.ndim)
print(f"Shape of arr2:", arr2.shape)
print(f"Array arr2:", arr2)
print(f"First row of arr2:", arr2[0])
print(f"From 1st to 3rd row:\n", arr2[0:3])
print(f"From 2nd till last:\n", arr2[1:])
print(f"Every 2nd row:\n", arr2[::2])   # or arr2[0:4:2]
print(f"Rows in reverse:\n", arr2[::-1])
print(f"Row 1:\n", arr2[0])  # or arr2[:,0]
print(f"first 3 column of all the rows:\n", arr2[:, 0:3])
print(f"skip first column and print all the rest column:\n", arr2[:, 1:])
print(f"alternate column till the rest column:\n", arr2[:, 1::2])
print(f"Column in reverse:\n", arr2[:, ::-1])
print(f"first 4 quadrant: \n", arr2[0:2,0:2])




