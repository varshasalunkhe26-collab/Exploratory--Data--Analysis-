
import pandas as pd

data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
    "Gender": ["Female", "Male", "Female", "Male", "Female",
               "Male", "Female", "Male", "Female", "Male"],
    "Study_Hours": [5, 2, 6, 3, 7, 1, 4, 5, 2, 6],
    "Attendance": [90, 65, 95, 70, 98, 55, 85, 88, 60, 92],
    "Math_Score": [85, 55, 92, 60, 96, 45, 78, 82, 50, 90],
    "Science_Score": [88, 58, 95, 65, 94, 40, 80, 85, 52, 93]
}

df = pd.DataFrame(data)

df.to_csv("dataset.csv", index=False)

print("Dataset created successfully!")
print(df.head())
