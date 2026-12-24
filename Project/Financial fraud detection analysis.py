import pandas as pd
import numpy as np

df = pd.read_csv("Fraud detection data.csv")
print(df.head(5))
print(df.tail())
(df.info())
print(df.describe())

orignal_sender_balance = np.array(df['oldbalanceOrg'])
print(orignal_sender_balance)
print(type(orignal_sender_balance))
print(orignal_sender_balance.dtype)
print(orignal_sender_balance.shape)
print(orignal_sender_balance.ndim)

fraud_column  = np.array(df['isFraud'])
print(fraud_column)
print(type(fraud_column))
print(fraud_column.dtype)
print(fraud_column.shape)
print(fraud_column.ndim)

recipient_balance_two_dim_array = np.array(df[['oldbalanceDest', 'newbalanceDest']])
print(recipient_balance_two_dim_array)
print(recipient_balance_two_dim_array.dtype)
print(recipient_balance_two_dim_array.shape)
print(recipient_balance_two_dim_array.ndim)

transaction_attributes = np.array(df[['amount', 'isFraud', 'step']])
print(transaction_attributes)

# Standard deviation used to understand the spread of step and is Fraud
# Understanding spread is useful for comparison
# Mean used to understand average fraud and average recorded time step
# Axis=0 used to calculate down step and isFraud columns separately
transaction_time_and_fraud= np.array(df[['step', 'isFraud']])
print(np.mean(transaction_time_and_fraud, axis=0))
print(np.std(transaction_time_and_fraud, axis=0))

Calculate_amount = pd.DataFrame(df, columns =['amount'])
print(calculate_amount)

# Sender balance change column added to the dataset
df['sender_balance_change'] = df['oldbalanceOrg'] - df['newbalanceOrig']

print(df[110:115])

print(df['isFraud'].value_counts())

# Group by used to separate transactions into groups, isFraud mean calculated number of fraudulent calculations in each amount category
print(df.groupby('Amount Category')['isFraud'].mean())
print(df.groupby('Amount Category')['amount'].mean())

Lowest_sender_balance= df.sort_values(by=['newbalanceOrig'], ascending=True)
print(Lowest_sender_balance.head())

fraud_transactions = df.loc[df['isFraud'] == 1]
print(fraud_transactions)

median_balances_dest = df[['oldbalanceDest', 'newbalanceDest']].median()
print(median_balances_dest)

fraud_mode = df[['isFraud']].mode()
print(fraud_mode)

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

import gradio as gr

interface = gr.Interface(
    fn=predict_df,
    inputs=[
        gr.Number(label='oldbalanceOrg'),
        gr.Number(label='oldbalanceDest'),
        gr.Number(label='amount')
    ],
    outputs="text",
    title="Financial fraud detection analysis"
)
interface.launch()




















