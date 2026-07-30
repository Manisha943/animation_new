import numpy as np
# arr=np.array([23,43,56,98,78,77])
# print(arr)
# print(arr.dtype)
# print(arr.shape)
# print(arr.itemsize)
# print(arr.nbytes)

arr=np.loadtxt("weather_data.csv",delimiter=",",skiprows=1,
              usecols=[1,2,3])
arr.shape

