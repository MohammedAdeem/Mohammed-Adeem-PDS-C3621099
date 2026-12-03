# Week 1/ Tutorial 1.2
# Task 1
# Import required libraries
import pandas as pd
import seaborn as sns

#Task 2
# Load the built-in Iris dataset
iris = sns.load_dataset('iris')
# Dataset cannot be retrieved due to an SSL certificate error, seaborn is installed, AI was used to assist me with this
#issue
# Display the first 5 rows of the dataset
print(dataset.head())

# Task 3
# Q1: What does one row represent?
# Measurements of a flower

# Q2: What does one column represent?
# One column represents the sepal length of the species

# Q3: How many rows and columns are there?
# 150 rows and 5 columns.

# I could not load the Iris dataset, so AI  was used to give me the table so I could answer the questions

# Task 4
# Select the first row
print(iris.iloc[0])

# Select a range of rows
print(iris.iloc[10:20])

# Select two specific columns
print(iris[['sepal_length', 'petal_length']])

# Task 5/ Finding flowers that belong to setosa
selected = students[students['Species'] == 'Setosa']
print(selected)



