import numpy as np

# array and scalar broadcasting
arr = np.array([[1,2,3],[4,5,6]])
print(arr+ 10)

arr2= np.array([[1,2,3],[4,5,6]])
vector= np.array([1,0,-1])
print(arr2+vector)

#aggregation functions in python
arr3 = np.array([[1,2,3],[4,5,6]])

print("sum of all elements = ", np.sum(arr3))
print("avarage of all elements = ", np.mean(arr3))
print("max of all elements = ", np.max(arr3))
print("min of all elements = ", np.min(arr3))
print("standard devation of all elements = ", np.std(arr3))
print("sum along rows = ", np.sum(arr3, axis=1))
print("sum along columns = ", np.sum(arr3, axis=0))

# boolean indexing and filtering
arr4= np.array([1,2,3,4,5,6])

evens= arr4[arr4 % 2 ==0]
print("evevn number of array = ", evens)

arr4[arr4>3]=0
print("modified array = ", arr4)

#using random function to produce matrix
np.random.seed(20) 
random_f=np.random.rand(3,3)
print(random_f)

random_i=np.random.randint(1,100, size=(4,4))
print(random_i)



