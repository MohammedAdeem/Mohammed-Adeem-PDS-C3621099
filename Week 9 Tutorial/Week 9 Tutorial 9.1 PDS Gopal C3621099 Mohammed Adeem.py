# Save model using pickle

import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
import pickle
from sklearn.linear_model import LinearRegression

# Load the diabetes dataset: AI gave a different code because the wrong shape of the data was being displayed.
dataframe = pd.read_csv('Diabetes data', sep=None, engine='python')
print(dataframe.shape)
print(dataframe.columns.tolist())
print(dataframe.head())

# Convert the DataFrame into an array
array = dataframe.values

# Separate features and target
X = array[:, 0:8]
Y = array[:, 8]

test_size = 0.33
seed = 7

# Extra commands taken from AI to verify the output
print(X.shape)
print(Y.shape)

# Splitting the dataset
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(
    X, Y, test_size=test_size, random_state=seed
)

# Commands taken from AI to verify the data has split
print(X_train.shape)
print(X_test.shape)
print(Y_train.shape)
print(Y_test.shape)

# Create the logistic regression model
model = LogisticRegression(solver='lbfgs', max_iter=1000)

# Training the model
model.fit(X_train, Y_train)

# Saving the model
filename = 'finalized_model.sav'
pickle.dump(model, open(filename, 'wb'))

# Load the model
loaded_model = pickle.load(open(filename, 'rb'))

# Evaluate the model
result = loaded_model.score(X_test, Y_test)

print(result)

# Exercise Task 1

# What is the purpose of my application?
# Use the data of each patient to determine if they can get diabetes

# What information would the user enter?
# Information such as age, BP and insulin levels.

# What would the model predict?
# How likely they are of getting diabetes

# How would serialization benefit the application?
# It will train the model

# Import required libraries
import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LinearRegression
import pickle

# Load air quality dataset
dataframe = pd.read_csv('Air quality', sep=';', decimal='\t')

# Inspect the dataset, see the structure and what it contains
print(dataframe.head())
print(dataframe.shape)
print(dataframe.columns)

# Replace missing measurements
dataframe = dataframe.replace(-200, float('nan'))

# Inspect missing values
print(dataframe.isna().sum())

# Select input features and target
features = ['CO(GT)', 'NOx(GT)', 'T']
target = 'PT08.S1(CO)'
print(dataframe[features + [target]].dtypes)

# Select relevant columns and clean missing measurements
clean_data = dataframe[features + [target]]
clean_data = clean_data.replace(-200, float('nan'))
clean_data = clean_data.dropna()

X = clean_data[features]
Y = clean_data[target]

print(X.shape)
print(Y.shape)

test_size = 0.33
seed = 7

# Splitting the dataset
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(
    X, Y, test_size=test_size, random_state=seed
)

# Training the model
model = LinearRegression()
model.fit(X_train, Y_train)

# Save the Air Quality model
filename = 'your_model_name.sav'
pickle.dump(model, open(filename, 'wb'))

# Loading the Air quality model
loaded_model = pickle.load(open(filename, 'rb'))

# Evaluate the model using the testing data
result = loaded_model.score(X_test, Y_test)

print(result)


