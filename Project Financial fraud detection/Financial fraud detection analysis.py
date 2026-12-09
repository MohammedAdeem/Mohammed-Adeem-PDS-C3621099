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


# Using arrays to describe elements of the oldbalanceOrg column
arr = np.array(df['oldbalanceOrg'])
print(arr)
print(type(arr))
print(arr.dtype)
print(arr.shape)
print(arr.ndim)

# Using arrays to describe elements of the isFraud column
arr = np.array(df['isFraud'])
print(arr)
print(type(arr))
print(arr.dtype)
print(arr.shape)
print(arr.ndim)

df = pd.DataFrame('Fraud detection data.csv',) columns =['amount', 'Amount Category'])
columns =['amount', 'Amount Category'])








