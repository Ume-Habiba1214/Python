import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
import matplotlib.pyplot as plt

f=fetch_california_housing(as_frame=True).frame

x=f["MedInc"].to_numpy()
y=f["MedHouseVal"].to_numpy()

def predict(x,theta0,theta1):
    prediction = theta0 + (theta1*x)
    return prediction

def l2_risk(y,y_predict):
        error= (y-y_predict)**2
        mse=np.mean(error)
        return mse


def gradients(x,y,theta0,theta1):
    y_hat = predict(x, theta0, theta1)                 # predictions for all districts
    residual = y - y_hat                # real minus predicted
    g0 = -2*np.mean(residual)                      # slope for θ₀: -2 times the mean of the residuals
    g1 =  -2*np.mean(residual*x)                   # slope for θ₁: -2 times the mean of (residual * x)
    return g0, g1

history=[]
alpha = 0.01
n_iter = 2000
theta0 = 0
theta1 = 0
for i in range(n_iter):
    g0,g1 = gradients(x,y,theta0,theta1)
    theta0 = theta0 - alpha * g0
    theta1 = theta1 - alpha * g1
    if i % 200 == 0:
        mse = l2_risk(y,predict(x, theta0, theta1)) 
        print(f"{i:5d}  θ0={theta0:.4f}  θ1={theta1:.4f}  MSE={mse:.5f}")
    history.append(l2_risk(y, predict(x, theta0, theta1)))

plt.plot(history[10:])
plt.xlabel("iteration"); plt.ylabel("MSE")
plt.show()
