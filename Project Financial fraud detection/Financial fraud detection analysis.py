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

# Standard deviation used to understand the spread of step and is Fraud
# Mean used to understand average transaction time and average fraud
# Axis=0 used to calculate down step and isFraud columns separately
step= np.array(df[['step', 'isFraud']])
print(np.mean(step, axis=0))
print (np.std(step, axis=0))

# Displays amount column, shows missing value in the second category
Calculate_amount = pd.DataFrame(df, columns =['amount'])
print (Calculate_amount)

# Amount spent column added to the dataset
df['sender_balance_change'] = df['oldbalanceOrg'] - df['newbalanceOrig']

# Delete column Amount category from the dataset
# del df['Amount Category']

# Displaying rows 110-115 in the dataset
print(df[110:115])

# Command shows how many fraudulent and non-fraudulent transactions occurred in the dataset
print(df['isFraud'].value_counts())

# Group by used to separate transactions into groups, isFraud mean calculated number of fraudulent calculations in each group
print(df.groupby('Amount Category')['isFraud'].mean())
print(df.groupby('Amount Category')['amount'].mean())

Lowest_sender_balance= df.sort_values(by=['newbalanceOrig'], ascending=True)
print(Lowest_sender_balance.head())

fraud_transactions = df.loc[df['isFraud'] == 1]
print(fraud_transactions)

median_balances_dest = df[['oldbalanceDest', 'newbalanceDest']].median()
print(median_balances_dest)

fraud_transactions = df[['isFraud']].mode()
print(fraud_transactions)

amount_variance = df['amount'].var()
print(amount_variance)

amount_skewness = df['amount'].skew()
print(amount_skewness)

orignal_old_new_balances_correlation = df[['oldbalanceDest', 'newbalanceDest']].corr()
print(orignal_old_new_balances_correlation)

missing_data = df.isnull().sum()
print(missing_data)

repeating_records = df.duplicated().sum()
print(repeating_records)

# Missing numerical values have been replaced with median, string values replaced with mode
# Replacing these values was crucial because too much data would have been lost through cleaning
df['step'] = df['step'].fillna(df['step'].median())
df['type'] = df['type'].fillna(df['type'].mode()[0])
df['amount'] = df['amount'].fillna(df['amount'].median())
df['Amount Category'] = df['Amount Category'].fillna(df['Amount Category'].mode()[0])
df['oldbalanceOrg'] = df['oldbalanceOrg'].fillna(df['oldbalanceOrg'].median())
df['newbalanceOrig'] = df['newbalanceOrig'].fillna(df['newbalanceOrig'].median())
df['oldbalanceDest'] = df['oldbalanceDest'].fillna(df['oldbalanceDest'].median())
df['newbalanceDest'] = df['newbalanceDest'].fillna(df['newbalanceDest'].median())
df[''] = df['sender_balance_change'].fillna(df['sender_balance_change'].median())
print(df.isnull().sum())

# Unusual bank balances for the individual receiving the money may provide useful evidence for a fraud detection case, therefor outliers shouldn't be removed
import matplotlib.pyplot as plt
identifying_outliers = df.boxplot(column='oldbalanceDest')
plt.savefig('recipient_balance_boxplot.png')
plt.show()

clean_duplicated_data = df.drop_duplicates()
print(clean_duplicated_data)

df ['amount'].hist(bins=30)
plt.xlabel('Transaction Amount')
plt.ylabel('Frequency')
plt.title('Distribution of Transaction amounts')
plt.savefig('Transaction_distibution_histogram.png')
plt.show()

df['isFraud'].value_counts().plot.bar()
plt.xlabel('Fraud classification')
plt.ylabel('Number of transactions')
plt.title('Distribution of Fraud and Non-fraud transactions')
plt.savefig('fraud_distribution_plot_bar.png')
plt.show()

import seaborn as sns
transaction_correlation = df[['oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest']].corr()
sns.heatmap(transaction_correlation, annot=True)
plt.title('Correlation in Transactions')
plt.savefig('Correlation in Transactions.png')
plt.show()
plt.tight_layout()

df.to_csv('Financial fraud detection data cleaned', index=True)
cleaned_data = pd.read_csv('Financial fraud detection data cleaned')
print(cleaned_data.shape)

# Means of 4 columns involved in transactions, function reduces repeated mean calculations
def calculate_average(column):
    return column.mean()
print(calculate_average(df['oldbalanceOrg']))
print(calculate_average(df['newbalanceOrig']))
print(calculate_average(df['oldbalanceDest']))
print(calculate_average(df['newbalanceDest']))


raw_df = pd.read_csv('Fraud detection data.csv')
Y= raw_df['isFraud']
X = raw_df[['oldbalanceOrg', 'oldbalanceDest', 'amount']]
print(X.head())
print(Y.head())

from sklearn.model_selection import train_test_split
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.2, random_state = 42, stratify=Y)

# Needed here
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='median')
X_train = imputer.fit_transform(X_train)
X_test = imputer.transform(X_test)

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

from sklearn.linear_model import LogisticRegression
transaction = LogisticRegression(max_iter=500, class_weight='balanced')
transaction.fit(X_train, Y_train)

transaction_prediction = transaction.predict(X_test)
print(transaction_prediction[:15])

from sklearn.metrics import accuracy_score
transaction_accuracy = accuracy_score(Y_test, transaction_prediction)
print(transaction_accuracy)

from sklearn.metrics import confusion_matrix
transaction_matrix = confusion_matrix(Y_test, transaction_prediction)
print(transaction_matrix)

from sklearn.metrics import classification_report
transaction_report = classification_report(Y_test, transaction_prediction)
print(transaction_report)

transaction_prediction = transaction.predict_proba(X_test)
print(transaction_prediction[:10])

import pickle
with open('transaction.pkl', 'wb') as file:
    pickle.dump((transaction, imputer, scaler), file)

with open('transaction.pkl', 'rb') as file:
    loaded_model, loaded_imputer, loaded_scaler = pickle.load(file)

# Comparison between the orignal and loaded model shows the loaded model can provide identical predictions
transaction_probability = loaded_model.predict_proba(X_test)
transaction_prediction = loaded_model.predict(X_test)
loaded_predictions = loaded_model.predict(X_test)
print(np.array_equal(transaction_prediction, loaded_predictions))

def predict_df(oldbalanceOrg, oldbalanceDest, amount):
    data = pd.DataFrame(
        [[oldbalanceOrg, oldbalanceDest, amount]],
        columns=['oldbalanceOrg', 'oldbalanceDest', 'amount'])
    data = loaded_imputer.transform(data)
    data = loaded_scaler.transform(data)
    prediction = loaded_model.predict(data)
    return ('fraud' if prediction [0] == 1 else 'not fraud')
print(predict_df(4731371.88, 283354.23, 421916.79))



















