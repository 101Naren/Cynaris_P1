#Visualization of data
#Allows to spot patterns, trends and outliers in spreadsheet

#Matplotlib - Low level control of over every element of a figure, highly customizable and flexible, works with numpy arrays and python lists.

import matplotlib.pyplot as plt

#define data
X_array = [1,2,3,4]
Y_array = [10,20,30,40]

#creating a plot
plt.plot(X_array,Y_array)
plt.show()

#customizing a plot
plt.title() # adds a main title

plt.xlabel() # Labels X-axis

plt.ylabel() # Labels Y-axis

plt.legend() # Addes a legend key(legend key is a color or pattern marker to the left of each legend label, legend is a box on a plot that maps each plotted element)

plt.grid() #Toggles grid lines

#Seaborn - Statistical Data visualization tool, integrated directly with a pandas data frames.

import seaborn as sns
sns.scatterplot(
    data=df,
    x="Total_bill",
    y="tip",
    hue="time"
)