from sklearn.datasets import fetch_california_housing
import pandas as pd
import matplotlib.pyplot as plt

df=fetch_california_housing(as_frame=True).frame
df.head()                  # first rows
df.shape                   # (rows, columns)
df.info()                  # column types + non-missing counts
print(df.isna().sum())            # missing values per column
print(df.describe())             # count, mean, std, min, max, quartiles

df["MedHouseVal"].hist(bins=50)          # histogram of one column
plt.show()


plt.scatter(df["MedInc"], df["MedHouseVal"], s=2, alpha=0.3)   # small, see-through dots
plt.xlabel("MedInc"); plt.ylabel("MedHouseVal"); plt.show()

print(df.corr()["MedHouseVal"].sort_values() )  # correlation of every column with the target