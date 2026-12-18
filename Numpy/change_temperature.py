import numpy as np
temps_c = np.array([12.5, 18.0, 25.3, 30.1, 8.7, 22.4, 27.9])
temps_f = temps_c* 9/5 + 32 
print(temps_f)

binary_temp= temps_c > 25
print (binary_temp)
print(temps_c[temps_c>25]) #the same True/False array can select values. This is called a boolean mask:

sum_of_hot_days=np.sum(binary_temp)
print(sum_of_hot_days)