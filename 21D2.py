import pandas  as pd
df = pd.read_csv("test.csv")

print(df.head())

df1 = df.drop("Manual2", axis=1)
print(df1.head())
df2 = df.drop(["Manual2","Auto_th_2"], axis=1)
print(df2.head())

df['Date'] = pd.to_datetime('2026-12-07')
print(df.head())
print(df.dtypes)

df1 = df.drop(df.index[1])
print(df1.head())

df1 = df.iloc[10:,]
print(df1.head())

df1 = df[df['unnamed: 0'] != 'Set1']
print(df1.tail())
