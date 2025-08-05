import numpy as np

arr = np.array([1,2,3,4,5,6,7])
print(arr)

arr2 = np.zeros((4,4))
print(arr2)

arr3 = np.ones((3,5))
print(arr3)

arr4= np.arange(1,20,2)
print(arr4)

arr5= np.linspace(2,3,5)
print(arr5)

arr6= np.array([1,2,3,4,5,6,7,8,9,10,11,12])
reshaped_array= arr6.reshape((2,6))
print(reshaped_array)

arr7= np.array([1,2,3])
expanded_array=arr7[:,np.newaxis]
print(expanded_array)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)
print(a*b)
print(a/b)

c= np.array([4,25,64])
print(np.sqrt(c))
print(np.sum(c))
print(np.mean(c))
print(np.min(c))
print(np.max(c))

indexing_array=[10,20,30,40,50,60,70,80,90]
print(indexing_array[1:3])
print(indexing_array[:3])
print(indexing_array[-4:-1])
print(indexing_array[2:])
