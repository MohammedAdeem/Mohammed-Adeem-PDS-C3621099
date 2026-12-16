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

# Two dimensional numpy array used to display values for columns oldbalanceDest and newbalanceDest
arr = np.array(df[['oldbalanceDest', 'newbalanceDest']])
print(arr)
# Commands to display data type, shape and dimension
print(arr.dtype)
print(arr.shape)
print(arr.ndim)

# Command used to display amount, isFraud and step
arr = np.array(df[['amount', 'isFraud', 'step']])
print(arr)
# Mean and standard deviation calculations for step
step = np.array(df['step'])
print(np.mean(step))

step = np.array(df['step'])
print(np.std(step))

# Mean and standard deviation calculations for is Fraud
isFraud = np.array(df['isFraud'])
print(np.mean(isFraud))

isFraud = np.array(df['isFraud'])
print(np.std(isFraud))

# Displays amount column, shows missing value in the second category
Calculate_amount = pd.DataFrame(df, columns =['amount'])
print (Calculate_amount)

# Amount spent column added to the dataset
df['amount_spent'] = df['oldbalanceOrg'] - df['newbalanceOrig']

# Delete column Amount category from the dataset
# del df['Amount Category']

# Displaying rows 110-115 in the dataset
print(df[110:115])

# Command shows how many fraudulent and non-fraudulent transactions occurred in the dataset
print(df['isFraud'].value_counts())

# Group by used to seperate transactions into groups, isFraud mean calculated number of fraudulent calculations in each group
print(df.groupby('Amount Category')['isFraud'].mean())


print(df.sort_values(by=''))












