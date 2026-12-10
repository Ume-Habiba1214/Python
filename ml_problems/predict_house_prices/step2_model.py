import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing


df=fetch_california_housing(as_frame=True).frame
x = df["MedInc"].to_numpy()
y = df["MedHouseVal"].to_numpy()
print(x.shape,y.shape)


def predict(x, theta0, theta1):
    prediction = theta0 + (theta1*x)
    return prediction


print("A:", predict(5, 0.5, 0.4) * 100000)
print("B:", predict(5, 2, 0 )* 100000)
print("C:", predict(5, 0, 1) * 100000)
print("D:", predict(5, 0.2, 0.5) * 100000)


plt.scatter(x, y , s=2, alpha=0.3)   # small, see-through dots
plt.xlabel("MedInc"); plt.ylabel("MedHouseVal"); plt.show()



x_line = np.linspace(0, 15, 100)     # 100 evenly spaced numbers from 0 to 15




plt.plot(x_line,(predict(x_line, 0.5, 0.4)), label="A")  # draw a line through the points
plt.plot(x_line,(predict(x_line, 2, 0)), label="B")  # draw a line through the points
plt.plot(x_line,(predict(x_line, 0, 1)), label="C")  # draw a line through the points
plt.plot(x_line,(predict(x_line, 0.2, 0.5)), label="D")  # draw a line through the points
plt.legend()  
plt.scatter(x, y, s=2, alpha=0.3)
plt.xlabel("MedInc"); plt.ylabel("MedHouseVal");
plt.ylim(0, 5.5)
plt.show()                      


