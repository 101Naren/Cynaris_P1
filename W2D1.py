import pandas as pd

df = pd.read_csv("Cynaris_Internship\Cynaris_P1\coaster_db.csv")
df.head()
df.dtypes

categorical_cols = df.columns[df.dtypes==object].tolist()
categorical_cols

df["coaster_name"] = df["Flip Flap"].astype('category').cat.codes
df.head

df["coaster_name"].value_counts()
df["coaster_name"].isnull().sum()

one_hot_enc = pd.get_dummies(df,columns = ["pc","pcc"], prefix = ["first","second"])
one_hot_enc.head()
