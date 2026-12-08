import numpy as np

a = np.array([1,2,3])
print(a)

b = np.array([[9.0,8.0,7.0],[6.0,5.0,4.0]])
print(b)

#dimension of an array
print(a.ndim)
print(b.ndim)

#shape of an array
print(a.shape)
print(b.shape)

#array data type and item size
print(a.dtype)
print(a.itemsize)
print(a.nbytes)

#Acessing and changing specific elements, rows, columns, etc.
c = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])

#getting a specific element
print(c[1,5])

#getting a specific row
print(c[0,:])

#getting a specific column
print(c[:,2])

#[startindex:endindex:stepsize] getting a specific part of the array
print(c[0,1:6:2])

#changing a specific element
c[1,5] = 20
print(c)

#3D examples
d = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(d)

#getting a specific element (work outside in)
print(d[0,1,1])

#replacing  
#b[:,1,:] = [[9,9,9],[8,8]]

#Initializing diff types of arrays

print(np.zeros((2,3,3,3)))

print(np.ones((4,2,2),dtype='int32'))

print(np.full((2,2),99)) #you are specifying 2 parameters, the shape and the value

print(np.random.rand(4,2)) #random numbers between 0 and 1

print(np.random.random_sample(c.shape))

print(np.random.randint(7,size=(3,3))) #random integers between 0 and 7

print(np.identity(5))

#repeating arrays
arr = np.array([[1,2,3]])
r1 = np.repeat(arr,3,axis=0)

#initializing a 2D array with a pattern
output = np.ones((5,5))
z = np.zeros((3,3))
z[1,1] = 9
print(z)
output[1:4,1:4] = z
print(output)

#Broadcasting operations: Allows to perform operations on arrays of different shapes without manually resizing them.

#1. Scalar broadcasting
e = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(e + 5) #adds 5 to each element of the array
print(e * 2) #multiplies each element of the array by 2
print(e - 3) #subtracts each element of the array by 3

#2. 1D and 2D array broadcasting
print(a+b)

#Vectorization: Vectorization is the ability to perform operations on entire arrays without the need for explicit loops.

#1. Arithmetic operations(
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a**2)

#2. Comparison operations
print(a>b)
print(a==b)
print(a<=b)
print(a!=b)

#3. Mathematical functions
print(np.sqrt(a))
print(np.square(b))
print(np.exp(c))
print(np.log(d))

#4. Aggregation functions
print(np.sum(a))
print(np.mean(b))
print(np.max(c))
print(np.min(d))
print(np.std(e))

#5. Vectorized matrix operations
print(a + b)
print(a * b)
print(b @ a)
print(a @ b.T)

# Broadcasting VS Vectorization
#Handles different array shapes || Performs operations on entire arrays
#Automatically expands compatible dimensions || Avoids explicit element-by-element Python loops 