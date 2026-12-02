# Importing packages

import numpy as np
import pandas as pd
import gradio as gr
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import warnings
warnings.filterwarnings('ignore')

# Read the dataset
data = pd.read_csv('Tutorial data diabetes.csv')

# Preview the dataset, show the first 5 rows
print(data.head())

# Show column names of the file
print(data.columns)

# Drop the column name 'outcome'
x = data.drop(['Outcome'], axis=1)
y = data['Outcome']

# Split the dataset
x_train, x_test, y_train, y_test= train_test_split(x,y)

# Scale the dataset
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

# Instatiate model

model = MLPClassifier(max_iter=1000, alpha=1)

# Train the model
model.fit(x_train, y_train)

# How accurate is the model on the training set
print("Model Accuracy on training set:", model.score(x_train, y_train))

# How accurate is the model on the test set
print("Model Accuracy on Test Set:", model.score(x_test_scaled, y_test))

# Create a function for gradio
#create a function for gradio
def diabetes(Pregnancies, Glucose, Blood_Pressure, SkinThickness, Insulin,BMI,Diabetes_Pedigree, Age):
    x = np.array([Pregnancies,Glucose,Blood_Pressure,SkinThickness,Insulin,BMI,Diabetes_Pedigree,Age])
    prediction = model.predict(x.reshape(1, -1))
    return prediction


outputs = gr.Textbox()
app = gr.Interface(fn=diabetes,
inputs=['number','number','number','number','number','number','number','number'],
outputs=outputs,description="This is a diabetes model")


app.launch(share=True)










