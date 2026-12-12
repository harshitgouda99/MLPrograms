import pandas as pd
import matplotlib.pyplot as plt

# Setup
d = pd.DataFrame({
    "Hours": [2, 3, 4, 5, 6, 7],
    "Marks": [40, 45, 50, 60, 65, 75],
})

# Q29. Correlation coefficient between study hours and marks
print("r =", round(d.Hours.corr(d.Marks), 4))

# Q30. Scatter plot for study hours and marks
plt.scatter(d.Hours, d.Marks)
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

# Q31. Display the correlation matrix using Pandas
print("\nCorrelation Matrix:")
print(d.corr().round(4))
