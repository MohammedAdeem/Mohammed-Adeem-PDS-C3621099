# Warm up, fix the code
import pandas as pd
d = {
    "Name": ["Tom", "James", "Ricky", "Vin", "Steve"],
    "Age": [25, 26, 25, 23, 30],
    "Rating": [4.23, 3.24, 3.98, 2.56, 3.20]
}
df = pd.DataFrame(d)
print(df.mean(numeric_only=True))

# Calculate the mean and median
d = {'Name':pd.Series(['Tom','James','Ricky','Vin','Steve','Smith','Jack',
   'Lee','Chanchal','Gasper','Naviya','Andres']),
   'Age':pd.Series([25,26,25,23,30,29,23,34,40,30,51,46]),
'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8,3.78,2.98,4.80,4.10,3.65])}

#Create a DataFrame
df = pd.DataFrame(d)
print ("Mean Values in the Distribution")
# Select only numeric columns for mean calculation
print(df.mean(numeric_only=True))
print ("*******************************")
print ("Median Values in the Distribution")
# Select only numeric columns for median calculation
print(df.median(numeric_only=True))

# Calculate the mode
d = {'Name':pd.Series(['Tom','James','Ricky','Vin','Steve','Smith','Jack',
   'Lee','Chanchal','Gasper','Naviya','Andres']),
   'Age':pd.Series([25,26,25,23,30,25,23,34,40,30,25,46])}
#Create a DataFrame
df = pd.DataFrame(d)
print(df.mode())

# Q1: Mean, median or Mode, which measure is best for “typical” age and why?
# Mean because it will calculate the average, whereas for mode 70 might be most recurring, whereas most of the people are under 30,
# for median ages on one side can be 20 and the other side over 70, mean will calculate and consider all values while the others
# wont.

# Standard deviation
d = {'Name':pd.Series(['Tom','James','Ricky','Vin','Steve','Smith','Jack',
   'Lee','Chanchal','Gasper','Naviya','Andres']),
   'Age':pd.Series([25,26,25,23,30,25,23,34,40,30,25,46]),
   'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8,3.78,2.98,4.80,4.10,3.65])}
#Create a DataFrame
df = pd.DataFrame(d)
# Calculate the standard deviation
print(df.std(numeric_only=True))

# Measuring skewness
d = {'Name':pd.Series(['Tom','James','Ricky','Vin','Steve','Smith','Jack',
                      'Lee','Chanchal','Gasper','Naviya','Andres']),
     'Age':pd.Series([25,26,25,23,30,25,23,34,40,30,25,46]),
     'Rating':pd.Series([4.23,3.24,3.98,2.56,3.20,4.6,3.8,3.78,2.98,4.80,4.10,3.65])}
#Create a DataFrame
df = pd.DataFrame(d)
print(df.skew(numeric_only=True))

# Impact of Outliers on Mean, Median, and Skewness
import numpy as np
np.random.seed(42) # for reproducibility
symmetric_data = np.random.normal(loc=30, scale=5, size=20).round(1)
# Ensure values are positive, relevant for 'age'
symmetric_data = symmetric_data[symmetric_data > 0]
df_symmetric = pd.DataFrame({'Value': symmetric_data})
print("Original Symmetric Dataset (first 5 rows):\n", df_symmetric.head())
print("\n--- Initial Statistics ---")
print(f"Mean: {df_symmetric['Value'].mean():.2f}")
print(f"Median: {df_symmetric['Value'].median():.2f}")
print(f"Skewness: {df_symmetric['Value'].skew():.2f}")

# Introducing a high outlier
df_high_outlier = df_symmetric.copy()
df_high_outlier.loc[len(df_high_outlier)] = 100 # Add a very high value
print("Dataset with High Outlier (last 5 rows):\n", df_high_outlier.tail())
print("\n--- Statistics with High Outlier ---")
print(f"Mean: {df_high_outlier['Value'].mean():.2f}")
print(f"Median: {df_high_outlier['Value'].median():.2f}")
print(f"Skewness: {df_high_outlier['Value'].skew():.2f}")
print("\nExplanation:\n- The Mean increased significantly, pulled towards the high outlier.\n- The Median changed much "
"less, as it's only affected by its position.\n- The Skewness became strongly positive (right-skewed), indicating the "
"presence of a high value pulling the 'tail' to the right.")

# Introducing a low outlier
df_low_outlier = df_symmetric.copy()
df_low_outlier.loc[len(df_low_outlier)] = 5 # Add a very low value
print("Dataset with Low Outlier (last 5 rows):\n", df_low_outlier.tail())
print("\n--- Statistics with Low Outlier ---")
print(f"Mean: {df_low_outlier['Value'].mean():.2f}")
print(f"Median: {df_low_outlier['Value'].median():.2f}")
print(f"Skewness: {df_low_outlier['Value'].skew():.2f}")
print("\nExplanation:\n- The Mean decreased, pulled towards the low outlier.\n- The Median again changed relatively "
"little.\n- The Skewness became negative (left-skewed), indicating the presence of a low value pulling the 'tail' to the left.")

# Describe how each measure changed and explain why skewness is particularly sensitive to outliers ?
# Mean increased when the high outlier was introduced, median stayed the same and the skewness increased dramatically.
# When the low outlier was introduces, mean decreased, median stayed the same and skewness decreased.
# Because an extreme value pulls the skewness to one direction, making it less symmetrical.

# Normal distribution
import matplotlib.pyplot as plt
mu, sigma = 0.5, 0.1
s = np.random.normal(mu, sigma, 1000)
# Create the bins and histogram
count, bins, ignored = plt.hist(s, 20, density=True)
# Plot the distribution curve
plt.plot(bins, 1/(sigma * np.sqrt(2 * np.pi)) *
    np.exp( - (bins - mu)**2 / (2 * sigma**2) ),       linewidth=3, color='y')
plt.show()

# Exploring normal distribution
import matplotlib.pyplot as plt
import numpy as np

def plot_normal_distribution(mu, sigma, num_samples=1000, bins=30,
color='skyblue', label='Generated Data'):
    # Generate random samples from a normal distribution
    s = np.random.normal(mu, sigma, num_samples)

    # Create the histogram
    count, bins, ignored = plt.hist(s, bins=bins, density=True,
    color=color, alpha=0.6, label=label)

    # Plot the theoretical probability distribution curve
    # Use the 'bins' from the histogram to define the x-axis for the curve
    x = np.linspace(min(bins), max(bins), 100)
    pdf = 1/(sigma * np.sqrt(2 * np.pi)) * np.exp( - (x - mu)**2 /
    (2 * sigma**2) )
    plt.plot(x, pdf, linewidth=2, color='red', label=f'PDF (mu={mu}, sigma={sigma})')

    plt.title(f'Normal Distribution: mu={mu}, sigma={sigma}')
    plt.xlabel('Value')
    plt.ylabel('Density')
    plt.legend()
    plt.grid(True)

# --- Task Part 1: Generate and Visualize Multiple Normal Distributions ---
plt.figure(figsize=(15, 5))
plt.subplot(1, 3, 1)
plot_normal_distribution(mu=0, sigma=1, color='lightgreen',
label='Dist 1 Data')
plt.subplot(1, 3, 2)
plot_normal_distribution(mu=5, sigma=0.5, color='salmon',
label='Dist 2 Data')
plt.subplot(1, 3, 3)
plot_normal_distribution(mu=-2, sigma=2, color='lightblue',
label='Dist 3 Data')
plt.tight_layout()
plt.show()

# Describe in your own words how changing μ affects the position of the distribution on
# the x-axis?
# The distribution becomes skewed


# Find at least two real-world examples of data that you would expect to follow a normal distribution and briefly
# explain why?
# Adult human height because human height depends on different genes, each gene contributes to the overall height, when
# these small contributions are added together, it forms a normal distribution (Slavskii et al., 2021)
# A second example is blood pressure, and it is also because many small factors contribute to BP, which is why it will
# be an example of normal distribution (Seidel and Scholl, 2017).

# Dataset with slight positive
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
np.random.seed(42)
Weight_cut = np.random.normal(10, 2, 50)
Weight_cut = np.append(Weight_cut, [14, 15])
print("Mean:", np.mean(Weight_cut))
print("Standard deviation:", np.std(Weight_cut))
print("Skewness:", pd.Series(Weight_cut).skew())
plt.figure()
plt.hist(Weight_cut, bins=15, edgecolor="black")
plt.xlabel("Weight")
plt.ylabel("Frequency")
plt.title("Slightly Positively Skewed Distribution")
plt.savefig("histogram.png")
plt.show()

# Correlation comparison
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.datasets import load_iris

# Load the Iris dataset locally
iris = load_iris(as_frame=True)
df = iris.data
# Create and save the pairplot
graph = sns.pairplot(df, kind="scatter")
graph.savefig("iris_pairplot.png")
# Calculate and display the correlation matrix
correlation_matrix = df.corr(numeric_only=True)
print(correlation_matrix)
# Create and save the heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(correlation_matrix, annot=True,
            cmap="coolwarm", fmt=".2f")
plt.title("Overall Feature Correlation in Iris Dataset")
plt.savefig("iris_heatmap.png")
# Display the location of the saved images
print("Images saved in:", os.getcwd())
plt.show()

# Which two features have the strongest positive correlation overall? Which have the weakest?
# Petal length and petal width have the strongest correlation, sepal length and width have the weakest.