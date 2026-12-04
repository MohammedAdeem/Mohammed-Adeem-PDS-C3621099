# Step 1
import matplotlib

# Checking Matplotlib Version
print(matplotlib.__version__)

# Add 3 imports
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# Step 2
# Draw a line between two coordinates
xpoints = np.array([0, 6])
ypoints = np.array([0, 250])

plt.plot(xpoints, ypoints)
plt.show()

# Step 3
# Plot values using default x-coordinates
ypoints = np.array([3, 8, 1, 10, 5, 7])

plt.plot(ypoints)
plt.show()

# Step 4
# Highlight individual data points
ypoints = np.array([3, 8, 1, 10])

plt.plot(ypoints, marker='o')
plt.show()

# Step 5
# Visualise average pulse against calories burned
x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
y = np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])

plt.plot(x, y)

plt.title("Sports Watch Data")
plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")

plt.show()

# Step 6
# Display two graphs vertically
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 1, 1)
plt.plot(x, y)

y = np.array([10, 20, 30, 40])

plt.subplot(2, 1, 2)
plt.plot(x, y)
plt.show()

# Step 7
# Display six graphs in one figure
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 1)
plt.plot(x, y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 2)
plt.plot(x, y)

x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 3)
plt.plot(x, y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 4)
plt.plot(x, y)

x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 5)
plt.plot(x, y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 6)
plt.plot(x, y)

plt.show()

# Step 8
# Compare two groups using a scatter plot
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x, y, color='hotpink')

x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x, y, color='#88c999')

plt.show()

# Step 9
# Represent numerical values using colours
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
colors = np.array([0,10,20,30,40,45,50,55,60,70,80,90,100])

plt.scatter(x, y, c=colors, cmap='viridis')
plt.colorbar()
plt.show()

# Step 10
# Compare values across categories
x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])

plt.bar(x, y, color="red")
plt.show()

# Step 11
# Visualise the frequency distribution of heights
x = np.random.normal(170, 10, 250)

plt.hist(x)
plt.show()

# Step 12
# Display the proportions of four fruits
y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(y, labels=mylabels)
plt.legend(title="Four Fruits:")
plt.show()

# Step 13
# Visualise a normal distribution
from numpy import random
sns.kdeplot(random.normal(size=1000))
plt.show()

# Step 14
# Visualise the relationship between sepal measurements
data = sns.load_dataset("iris")
sns.lineplot(x="sepal_length", y="sepal_width", data=data)
plt.show()

# Step 15
# Display two Seaborn plots side by side
data = sns.load_dataset("iris")
def graph():
    sns.lineplot(x="sepal_length", y="sepal_width", data=data)
plt.subplot(121)
graph()
plt.subplot(122)
graph()
plt.show()

# Step 16
# Arrange multiple graphs using a grid
data = sns.load_dataset("iris")
def graph():
    sns.lineplot(x="sepal_length", y="sepal_width", data=data)
axes1 = plt.subplot2grid(
    (7, 1), (0, 0), rowspan=2, colspan=1)
graph()
axes2 = plt.subplot2grid(
    (7, 1), (2, 0), rowspan=2, colspan=1)
graph()
axes3 = plt.subplot2grid(
    (7, 1), (4, 0), rowspan=2, colspan=1)
graph()
plt.tight_layout()
plt.show()

# Step 17
# Separate observations according to flower species
data = sns.load_dataset("iris")
plot = sns.FacetGrid(data, col="species")
plot.map(plt.plot, "sepal_width")
plt.show()

# Step 18
# Visualise pairwise relationships
data = sns.load_dataset("flights")
plot = sns.PairGrid(data)
plot.map(plt.plot)
plt.show()

# Step 19
# Compare average sepal length across species
data = sns.load_dataset("iris")
sns.barplot(x='species', y='sepal_length', data=data)
plt.show()

# Step 20
# Compare the distribution of sepal width
data = sns.load_dataset("iris")
sns.boxplot(x='species', y='sepal_width', data=data)
plt.show()

# Step 21
# Compare all numerical features by species
data = sns.load_dataset("iris")
sns.pairplot(data=data, hue='species')
plt.show()

# Step 22
# Visualise correlations between numerical variables
data = sns.load_dataset("tips")
tc = data.corr(numeric_only=True)
sns.heatmap(tc)
plt.show()
