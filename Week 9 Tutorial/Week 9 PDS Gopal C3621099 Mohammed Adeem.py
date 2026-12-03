# Save model using pickle

import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
import pickle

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


