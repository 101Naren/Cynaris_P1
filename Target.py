import numpy as np
import pandas as pd

data = pd.read_csv("students.csv")

print("ORIGINAL DATASET:")
print(data)

numeric_data = data.select_dtypes(include=np.number)

arr = numeric_data.to_numpy()

print("\nNUMPY ARRAY:")
print(arr)

mean = np.mean(arr, axis=0)

print("\nMEAN:")
print(mean)

std = np.std(arr, axis=0)

print("\nSTANDARD DEVIATION:")
print(std)

marks = data[["Maths", "Science", "English"]].to_numpy()

correlation = np.corrcoef(marks, rowvar=False)

print("\nCORRELATION MATRIX:")
print(correlation)

print("\nMAXIMUM VALUES:")
print(np.max(arr, axis=0))

print("\nMINIMUM VALUES:")
print(np.min(arr, axis=0))

print("\nTOTAL MARKS PER STUDENT:")
total_marks = np.sum(marks, axis=1)
print(total_marks)

print("\nSORTED MATHS MARKS:")
sorted_marks = np.sort(marks[:, 0])
print(sorted_marks)

print("\nSTUDENTS WITH MATHS ABOVE 80:")
filtered = data[data["Maths"] > 80]
print(filtered)

print("\nBROADCASTING:")

# Add 5 bonus marks to every subject
bonus_marks = marks + 5

print(bonus_marks)

print("\nVECTORIZATION:")

# Calculate average marks per student
average_marks = np.mean(marks, axis=1)

print(average_marks)

print("\nNORMALIZED MARKS:")

normalized = (marks - np.min(marks, axis=0)) / (
    np.max(marks, axis=0) - np.min(marks, axis=0)
)

print(normalized)

print("\nRESHAPED ARRAY:")

reshaped = marks.reshape(7, 3)

print(reshaped)

print("\nUNIQUE MATHS MARKS:")
print(np.unique(marks[:, 0]))


print("\nALL OPERATIONS COMPLETED!")