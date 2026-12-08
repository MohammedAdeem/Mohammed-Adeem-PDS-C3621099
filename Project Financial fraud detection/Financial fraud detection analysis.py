# Commands from lecture 1
import pandas as pd
import numpy as np

# Display the first 5 rows of the dataset
df = pd.read_csv("Fraud detection data.csv")
print (df.head(5))

# Display the last 5 rows of the dataset
print(df.tail())

# Shape of the dataset
df = pd.read_csv("Fraud detection data.csv")
print(df.info())

# Dataset summarized
print(df.describe())

# Commands for lecture 2
# Create an array, assistance taken from chatgpt to correct the command
arr = np.array(df['oldbalanceOrg'])
print(arr)
print(type(arr))

arr = np.array(df['oldbalanceOrg'])


