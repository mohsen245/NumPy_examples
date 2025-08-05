import numpy as np

myarray=np.arange(1,100)
print(myarray)

Omatrix=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(Omatrix)
print(Omatrix.T)
print(Omatrix*Omatrix.T)

Omatrix=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print(np.sum(Omatrix))

total=0
for a in range (1,13) :
    total+=a
print(total)