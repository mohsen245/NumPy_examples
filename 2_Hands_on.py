import numpy as np

# Generate a random data set by integer numbers from 1 to 50
dataset = np.random.randint(1,51, size=(5,5))
print("random dataset \n", dataset)

# filter values >25 and replace them with zero
dataset[dataset>25]=0
print("filtered dataset \n",dataset)

# calculate summery statstics
print("sum of elements \n" , np.sum(dataset))
print("avrage of elements \n" , np.mean(dataset))
print("standard deviation \n" , np.std(dataset))
