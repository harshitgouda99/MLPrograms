import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Q50. Load the dataset using Pandas
df = pd.read_csv("StudentsPerformance.csv")

# Q51. Display the first 10 and last 5 records
print("First 10 rows")
print(df.head(10).to_string(index=False))
print("\nLast 5 rows")
print(df.tail(5).to_string(index=False))

# Q52. Total number of rows and columns
print("\nShape (rows, columns):", df.shape)

# Q53. Display column names and data types
print("\nData types:\n", df.dtypes)

# Q54. Identify missing values in each column
print("\nMissing values per column")
print(df.isnull().sum())

# Q55. Identify and remove duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# Q56. Mean, median, mode and standard deviation of numerical columns
scores = ["math score", "reading score", "writing score"]
s = pd.DataFrame({
    "Mean": df[scores].mean(),
    "Median": df[scores].median(),
    "Mode": df[scores].mode().iloc[0],
    "Std": df[scores].std(),
})
print("\nSummary Statistics:\n", s.round(2))

# Q57. Handle missing values using suitable methods
for c in df.columns:
    if df[c].isnull().any():
        if pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].fillna(df[c].median())
        else:
            df[c] = df[c].fillna(df[c].mode()[0])
print("\nMissing values after cleaning:", df.isnull().sum().sum())

# Q58. Generate at least 2 histograms
fig, ax = plt.subplots(1, 3, figsize=(12, 3))
for a, c in zip(ax, scores):
    a.hist(df[c], bins=20, edgecolor="black")
    a.set_title("Histogram of " + c)
plt.tight_layout()
plt.show()

# Q59. Generate at least 2 box plots
fig, ax = plt.subplots(1, 3, figsize=(12, 3))
for a, c in zip(ax, scores):
    a.boxplot(df[c])
    a.set_title("Box plot of " + c)
plt.tight_layout()
plt.show()

# Q60. Generate a correlation heatmap
plt.figure(figsize=(5.5, 4))
sns.heatmap(df[scores].corr(), annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Q61. Generate at least 2 scatter plots
fig, ax = plt.subplots(1, 2, figsize=(9, 3.5))
ax[0].scatter(df["reading score"], df["writing score"], s=10)
ax[0].set_xlabel("Reading score")
ax[0].set_ylabel("Writing score")
ax[1].scatter(df["math score"], df["reading score"], s=10)
ax[1].set_xlabel("Math score")
ax[1].set_ylabel("Reading score")
plt.tight_layout()
plt.show()

# Q62. Identify outliers in numerical columns (IQR method)
print("\nOutliers count:")
for c in scores:
    q1, q3 = df[c].quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers = ((df[c] < q1 - 1.5 * iqr) | (df[c] > q3 + 1.5 * iqr)).sum()
    print(c, "outliers:", outliers)

# Q63. Save the cleaned dataset as a new CSV file
df.to_csv("StudentsPerformance_cleaned.csv", index=False)
print("\nSaved StudentsPerformance_cleaned.csv")
```[cite: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
