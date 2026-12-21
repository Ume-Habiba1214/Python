import numpy as np
from sklearn.datasets import fetch_california_housing
np.set_printoptions(suppress=True)
df=fetch_california_housing(as_frame=True).frame
features = df.drop(columns="MedHouseVal").to_numpy()   # all 8 features → shape (20640, 8)
y=df["MedHouseVal"].to_numpy()
ones = np.ones(len(df))                                 # a column of 1s → shape (20640,)
X = np.column_stack([ones, features])                   # glue them side by side
print( X[:2])