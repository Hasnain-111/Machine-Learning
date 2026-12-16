import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8,9])
# reshape=arr.reshape((3,3))
# # print(reshape)

# arr_dimension = np.array([1,2,3])
# new = arr_dimension[3,np.newaxis]
# print(new)


# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)

# arr = np.array([4,16,25])
# print(np.sum(arr))
# print(np.sqrt(arr))
# print(np.max(arr))
# print(np.mean(arr))
# print(np.min(arr))

# basic mathematical operation
# a = np.arange(1,6)
# b = np.arange(6,11)
# print(a)
# print(b)

# print("Add:" , a+b)
# print("Subs", a-b)
# print("Multiply",a*b)
# print("Divide",a/b)

#matrix ops
m1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
transpose = m1.T
print(transpose)

m2 = np.array([[10,11,12],[13,14,15],[16,17,18]])
print(m1+m2)
