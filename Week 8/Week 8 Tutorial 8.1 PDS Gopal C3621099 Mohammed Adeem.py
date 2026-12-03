# Import required libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Read the dataset
dataset = pd.read_csv("Weight and height regression data",
                      sep=None, engine='python')

#Inspect the dataset
print(dataset.head())
print(dataset.isnull().sum())
print(dataset.shape)

# Gender against weight
x1 = dataset.iloc[:, 0].values
y1 = dataset.iloc[:, 2].values

plt.scatter(x1, y1, label='Gender', color='Green', s=50)
plt.xlabel('Gender')
plt.ylabel('Weight')
plt.title('Gender vs Weight')
plt.legend()
plt.show()

# Visualise the relationship between height and weight
x2 = dataset.iloc[:, 1].values
y2 = dataset.iloc[:, 2].values

plt.scatter(x2, y2, label='Height', color='Orange', s=50)
plt.xlabel('Height')
plt.ylabel('Weight')
plt.title('Height vs Weight')
plt.legend(loc="lower right")
plt.show()

# Independent variable - Height
X = dataset.iloc[:, 1:2].values
print(X.shape)

# Dependent variable - Weight
y = dataset.iloc[:, 2].values
print(y.shape)

# Splitting the dataset into training and testing set
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=123
)
print(X_train.shape)
print(X_test.shape)

# Building and training the model
from sklearn.linear_model import LinearRegression

regressor = LinearRegression()

# Train the model
regressor.fit(X_train, y_train)

# Predict the testing values
y_pred = regressor.predict(X_test)

# Model evaluation
print('Coefficients: ', regressor.coef_)

print("Mean squared error: %.2f" %
      np.mean((regressor.predict(X_test) - y_test) ** 2))

print('Variance score: %.2f' %
      regressor.score(X_test, y_test))

# Part 2; Salary regression
# Load and inspect the salary dataset
dataset = pd.read_csv("Salary regression data")

print(dataset.head())
print(dataset.isnull().sum())
print(dataset.shape)
print(dataset.columns)

# Step 2 loading and inspecting the salary regression data
dataset = pd.read_csv("Salary regression data", sep='\t')

print(dataset.head())
print(dataset.isnull().sum())
print(dataset.shape)
print(dataset.columns)

print(dataset.columns.tolist())
print(dataset.shape)

# Step 3
# Separate input features and target
X = dataset[['YearsExperience']].values
y = dataset['Salary'].values

print(X.shape)
print(y.shape)

# Step 4
# Relationship between the variables
plt.scatter(X, y)
plt.xlabel('YearsExperience')
plt.ylabel('Salary')
plt.title('Salary regression')
plt.show()

# Step 5
# Splitting the dataset
from sklearn.model_selection import train_test_split

# Step 6
# Training the model and making predictions
regressor = LinearRegression()
regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)
print(y_pred)

# Step 7
# Visualise salaries
# Compare actual and predicted values
plt.scatter(X_test, y_test, label='Actual')
plt.scatter(X_test, y_pred, label='Predicted')

plt.xlabel('YearsExperience')
plt.ylabel('Salary')
plt.title('Actual salary vs Predicted salary')
plt.legend()
plt.show()

# Step 8: Evaluation

# Calculate the regression coefficient
print('Coefficients:', regressor.coef_)

# Calculate the mean squared error
print("Mean squared error: %.2f" %
      np.mean((regressor.predict(X_test) - y_test) ** 2))

# Calculate the R-squared score
print('R-squared score: %.2f' %
      regressor.score(X_test, y_test))