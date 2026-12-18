import numpy as np
"""Normalizing: rescaling numbers to a common range, usually 0 to 1, so features are comparable.
Standardizing (z-score): rewriting each value as how many standard deviations it lies from the mean, so the result has mean 0 and std 1.
Standard deviation (std): the typical distance of the values from their mean, i.e. how spread out they are."""
scores=np.array([23, 34, 56, 78, 98, 75, 34])
mean=np.mean(scores)
std=np.std(scores)
print(mean,std)

z = (scores-mean)/std
print(np.round(z,2))

print(np.mean(z), np.std(z))