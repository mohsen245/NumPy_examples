import numpy as np

#create a 3D random array and compute statistics along specific axes
arr = np.random.randint(0, 10, (3, 2, 4))

print("Original 3D array:\n", arr)

# Mean across axis 0 (between blocks)
mean_axis0 = np.mean(arr, axis=0)
print("\nMean along axis 0 (shape 3x4):\n", mean_axis0)

# Sum across axis 1 (columns)
sum_axis1 = np.sum(arr, axis=1)
print("\nSum along axis 1 (shape 2x4):\n", sum_axis1)

# Max across axis 2 (rows)
max_axis2 = np.max(arr, axis=2)
print("\nMax along axis 2 (shape 2x3):\n", max_axis2)