import statistics as st
import numpy as np

# Setup
m = [45, 50, 55, 60, 60, 65, 70, 75, 80, 90]

# Q17. Calculate the mean
print("Mean =", np.mean(m))

# Q18. Calculate the median
print("Median =", np.median(m))

# Q19. Find the mode
print("Mode =", st.mode(m))

# Q20. Calculate the range
print("Range =", max(m) - min(m))

# Q21. Population variance and population standard deviation
print("Variance =", np.var(m))
print("Std Dev =", round(np.std(m), 3))
