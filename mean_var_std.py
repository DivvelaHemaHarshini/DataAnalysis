import numpy as np
def calculate(n):
    mean=np.mean(n)
    variane=np.var(n)
    standard_deviation=np.std(n)
    max=np.max(n)
    min=np.min(n)
    sum=np.sum(n)
    return mean, variane, standard_deviation, max, min, sum





n=np.arange(9)
print("Mean:", calculate(n)[0])
print("Variance:", calculate(n)[1])
print("Standard Deviation:", calculate(n)[2])
print("Max:", calculate(n)[3])
print("Min:", calculate(n)[4])
print("Sum:", calculate(n)[5])