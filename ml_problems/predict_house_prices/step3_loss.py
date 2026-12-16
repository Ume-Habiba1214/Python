import numpy as np
from sklearn.datasets import fetch_california_housing

df=fetch_california_housing(as_frame=True).frame
x = df["MedInc"].to_numpy()
y = df["MedHouseVal"].to_numpy()



def predict(x, theta0, theta1):
    prediction = theta0 + (theta1*x)
    return prediction


# Function that returns the mean of the absolute errors (MAE)
def l1_risk(y,y_predt):
    error=y-y_predt
    mae= np.mean(np.abs(error))
    return mae

# Function that returns the mean of the squared errors (MSE)
def l2_risk(y,y_pred):
    error=(y-y_pred)**2
    mse=np.mean(error)
    return mse



A_predict= predict(x, 0.5, 0.4) 
B_predict= predict(x, 2, 0 )
C_predict= predict(x, 0, 1) 
D_predict= predict(x, 0.2, 0.5) 

A_mae=l1_risk(y,A_predict)
A_mse=l2_risk(y,A_predict)

B_mae=l1_risk(y,B_predict)
B_mse=l2_risk(y,B_predict)

C_mae=l1_risk(y,C_predict)
C_mse=l2_risk(y,C_predict)

D_mae=l1_risk(y,D_predict)
D_mse=l2_risk(y,D_predict)

print(f"A  MSE: {A_mse:.3f}  MAE: {A_mae:.3f}")
print(f"B  MSE: {B_mse:.3f}  MAE: {B_mae:.3f}")
print(f"C  MSE: {C_mse:.3f}  MAE: {C_mae:.3f}")
print(f"D  MSE: {D_mse:.3f}  MAE: {D_mae:.3f}")

# --- Grid search: try many θ and keep the one with the smallest MSE ---
thetas0 = np.linspace(0, 1, 21)    # 0.00, 0.05, 0.10, … 1.00
thetas1 = np.linspace(0, 1, 21)
count=0
best_mse= 0.703
best_t0=0.5
best_t1=0.4
for t0 in thetas0:
    for t1 in thetas1:            # loop inside a loop → every combination
        count+=1
        new_mse=l2_risk(y,predict(x, t0, t1))
        if new_mse < best_mse:
            best_mse = new_mse
            best_t0 = t0
            best_t1 = t1

print(f"Best MSE: {best_mse}  Best Theta0: {best_t0}  Best Theta1: {best_t1}   Total  tries: {count}")
        

