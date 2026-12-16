import numpy as np

# arr = np.array([[1,2,3],[4,5,6]])
# # print(arr+10)

# vector = np.array([1,0,1])
# # print(arr+vector)

# arr = np.array([[1,2,3],[4,5,6]])
# print("addtion",np.sum(arr))
# print("Substration",np.diff(arr))
# print(("Mean",np.mean(arr)))
# print("Standard Deviation",np.std(arr))
# print("sum along the rows",np.sum(arr,axis=1))
# print("sum along the columns",np.sum(arr,axis=0))

# arr = np.array([1,2,3,4,5,6])
# evens = arr[arr %2 == 0]
# print(evens)

# arr[arr >3] =0
# print(arr)
np.random.seed(5)

# arr = np.random.rand(4,4)
# print(arr)

# new_arr = np.random.randint(1,10,size=(2,3))
# print(new_arr)

# arr = np.array([[1,2,3],[2,3,4],[5,6,7]])
# vector = np.array([1,0,1])

# result_add =  arr+vector
# print("Additon:",result_add)

# result_mul = arr*vector
# print("Multiplication:" ,result_mul)

matrix = np.random.randint(1,50,size=(5,5))
print("Original",matrix)

# data filteration
matrix[matrix >25] =0
print("Modified:",matrix)

# summary stats
print("Sum",np.sum(matrix))
print("Std",np.std(matrix))
print("Mean",np.mean(matrix))

