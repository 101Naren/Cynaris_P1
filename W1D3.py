
import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A': [1, 2, np.nan, 4, np.nan, 6, 7, 21],
    'B': [np.nan, 2, np.nan, 4, 5, 6, 7, np.nan],
    'C': ['apple', 'banana', 'orange', 'banana', np.nan, 'apple', 'apple', np.nan],
    'D': [np.nan, np.nan, np.nan, 'keep', 'drop', np.nan, np.nan, np.nan],
    'E': [None, 1, 2, 3, None, 5, 6, None],
    'F': [' spaced ', 'trim ', 'trim', ' spaced ', np.nan, 'clean', 'clean', ' spaced '],
    'G': ['Male', 'Female', 'Female', 'Male', 'Male', np.nan, 'Other', 'Male'],
    'H': [1, 2, 2, 3, 3, 3, 1, np.nan],
    'I': [10, 10, 20, 20, 30, 30, 30, 90]
})

print(df)

#Dropping rows with dropna()

print("------------------------------------------------------------------")
#A) Dropping rows with missing values:
df1 = df.dropna(axis=0, how = 'any')
print(df1)

print("------------------------------------------------------------------")

#B) Dropping rows where all vales are NaN:
df['J'] = [np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan]
df = df.dropna(axis=1, how = 'all')
print(df)

print("------------------------------------------------------------------")

#C) Dropping rows based on specific column:
df4 = df.dropna(thresh=5, axis=1)
print(df4)

print("------------------------------------------------------------------")

#D) Filling all missing values with a single value:
df5 = df.dropna(subset = ['A','B'])
print(df5)

print("------------------------------------------------------------------")

#Handling missing data with fillna()

#A) Filling all missing values with a single value:
df6 = df.fillna(0)
print(df6)

print("------------------------------------------------------------------")

#B) Forward fill:
df7 = df['A'].ffill()
print(df7)

print("------------------------------------------------------------------")

#C) Backward fill ith limit:
df8 = df['A'].bfill(limit=1)
print(df8)

print("------------------------------------------------------------------")

#D) Fill with different values per column:
df9 = df.fillna({'A': 99, 'B': 88})
print(df9)

print("------------------------------------------------------------------")

#Removing Duplicate values using drop_duplicates()

#A) Dropping full row duplicates:
df10 = df.drop_duplicates()
print(df10)

print("------------------------------------------------------------------")

#B) Dropping duplicates based on one column:
df11 = df.drop_duplicates(subset=['C'])
print(df11)

print("------------------------------------------------------------------")

#C) Keeping last duplicate:
df12 = df.drop_duplicates(subset=['H', 'I'], keep='last')
print(df12)

print("------------------------------------------------------------------")

#Replacing specific values using replace():
df13 = df.replace({'C': {'apple': 'APPLE'}})
print(df13)

print("------------------------------------------------------------------")

#Changing datatypes using astype():
df['A'] = df['A'].astype('float32')
df14 = df['A']
print(df14)

print("------------------------------------------------------------------")

#Trimming whitespace with str.strip():
df["F"]
df["F"][0], df["F"][1], df["F"][2], df["F"][3], df["F"][4], df["F"][5], df["F"][6], df["F"][7]
df17 = df["F"].str.strip()
print(df17)

print("------------------------------------------------------------------")

#Mapping and replacing values
df['Rating'] = [1,2,3,1,2,3,3,1]
df18 = df['Rating_Label'] = df['Rating'].map({1:'Bad', 2:'Okay', 3:'Good'})
print(df18)

print("------------------------------------------------------------------")

#Handling outliers
df['I'].clip(lower=df['I'].quantile(0.05),upper=df['I'].quantile(0.95))
print(df)

print("------------------------------------------------------------------")
#Applying a func using lambda

df['F'].apply(lambda x: x.strip().lower() if isinstance(x,str)else x)
print(df)

print("------------------------------------------------------------------")