
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset.csv")

# 1. Ask meaningful questions
print("\n===== EDA QUESTIONS =====")
print("1. Do study hours affect student marks?")
print("2. Does attendance influence performance?")
print("3. Which subject has the highest average score?")
print("4. Are there missing or duplicate values?")

# 2. Explore dataset
print("\n===== DATASET INFORMATION =====")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nData Types:")
print(df.dtypes)

# 3. Statistical summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# 4. Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 5. Duplicate values
print("\nDuplicate Records:", df.duplicated().sum())

# 6. Correlation
print("\n===== CORRELATION =====")
print(df.select_dtypes(include="number").corr())

# 7. Study hours vs marks
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="Study_Hours", y="Math_Score")
plt.title("Study Hours vs Math Score")
plt.savefig("study_hours.png")
plt.show()

# 8. Subject score comparison
plt.figure(figsize=(7, 5))
sns.barplot(data=df[["Math_Score", "Science_Score"]].melt(),
            x="variable", y="value")
plt.title("Average Subject Scores")
plt.savefig("subject_scores.png")
plt.show()

# 9. Attendance vs performance
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="Attendance", y="Math_Score")
plt.title("Attendance vs Math Score")
plt.savefig("attendance.png")
plt.show()

# 10. Correlation heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(df.select_dtypes(include="number").corr(),
            annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("correlation.png")
plt.show()

print("\nEDA Analysis Completed Successfully!")
