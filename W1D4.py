import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

plt.style.use('ggplot')

pd.set_option('display.max_columns', 200)
data_path = Path(__file__).resolve().with_name('coaster_db.csv')
df = pd.read_csv(data_path)
print(df)

# Basic understanding of data

# A) Shape of the data
shape = df.shape
print(shape)

# B) Head command
head = df.head(20)
print(head)

print(df.columns)  # Shows all the columns
print(df.dtypes)  # Shows the datatype of the columns
print(df.describe())  # Shows information about the numeric data sets

# Data preparation
df = df[[
    'coaster_name', 'Location', 'Status', 'Opening date', 'Manufacturer',
    'year_introduced', 'latitude', 'longitude', 'Type_Main', 'speed_mph',
    'height_ft', 'Inversions_clean', 'Gforce_clean'
]].copy()

# Rename columns and retain the renamed DataFrame.
df = df.rename(columns={
    'coaster_name': 'Coaster_Name',
    'Opening date': 'Opening_Date',
    'year_introduced': 'Year_Introduced',
    'Inversions_clean': 'Inversions',
    'Gforce_clean': 'Gforce'
})

# Convert numeric columns so plotting and correlation calculations are reliable.
numeric_columns = [
    'Year_Introduced', 'latitude', 'longitude', 'speed_mph',
    'height_ft', 'Inversions', 'Gforce'
]
for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors='coerce')

print(df.drop(['Opening_Date'], axis=1))  # Drop column from the displayed result

print(df.isna())  # Missing data values
print(df.isna().sum())  # Missing data values sum

print(df.duplicated(subset=['Coaster_Name']))
print(df.loc[df.duplicated()])

print(df.query('Coaster_Name == "Crystal Beach Cyclone"'))

df = df.loc[
    ~df.duplicated(subset=['Coaster_Name', 'Location', 'Opening_Date'])
].reset_index(drop=True)

# Data understanding

# A) Bar graph
ax = df['Year_Introduced'].value_counts() \
    .head(10) \
    .plot(kind='bar', title='Top years Coasters Introduced')
ax.set_xlabel('Year Introduced')
ax.set_ylabel('Count')
plt.show()

# Histogram
ax = df['speed_mph'].plot(kind='hist', bins=20,
                          title='Coaster Speed (mph)')
ax.set_xlabel('Speed (mph)')
plt.show()

# Feature relationships

# Scatterplot
df.plot(kind='scatter', x='speed_mph', y='height_ft',
        title='Coaster speed vs height')
plt.show()

# Scatterplot using seaborn
sns.scatterplot(x='speed_mph', y='height_ft', data=df)
plt.show()

# Comparing more than two columns
sns.pairplot(
    df,
    vars=['Year_Introduced', 'speed_mph', 'height_ft', 'Inversions', 'Gforce'],
    hue='Type_Main'
)
plt.show()

df_corr = df[[
    'Year_Introduced', 'speed_mph', 'height_ft', 'Inversions', 'Gforce'
]].dropna().corr()

sns.heatmap(df_corr, annot=True)
plt.show()

# Questioning the dataset
ax = df.query('Location != "Other"') \
    .groupby('Location')['speed_mph'] \
    .agg(['mean', 'count']) \
    .query('count >= 10') \
    .sort_values('mean') \
    .plot(kind='barh', figsize=(12, 5), title='Average Coaster Speed by Location')
ax.set_xlabel('Average Coaster Speed')
plt.show()