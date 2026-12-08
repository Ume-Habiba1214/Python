from sklearn.datasets import load_iris
import numpy as np
df = load_iris(as_frame=True).frame

print (f" {df.head()} ")
print ({df.shape}) 
print( df.columns )
print( df["target"].value_counts() )

X = df.drop(columns="target")   # all columns except target
y = df["target"].to_numpy()     # → NumPy array


print(y)

M = np.zeros((3, 4))
M[[0, 1, 2], [3, 0, 1]] = 1     # row 0 col 3, row 1 col 0, row 2 col 1
print(M)