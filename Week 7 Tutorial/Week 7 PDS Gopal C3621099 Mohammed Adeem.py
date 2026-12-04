# using list
import pandas as pd
product_data=[['e-book', 2000], ['plants', 6000], ['Pencil', 3000]] #
#2d list, similar to 2d array
indexes=[1,2,3]
columns_name=['product', 'unit_sold']
product_df = pd.DataFrame(data=product_data, index=indexes,
columns=columns_name)
# print(product_df)

# using dictionaries
product_data={'product': ['e-book', 'plants', 'Pencil'], 'unit_sold': [2000, 5000, 3000]}
product_df = pd.DataFrame(data=product_data)
print(product_df)

# using numpy array
import numpy as np
products = np.array([['','product','unit_sold'], [1, 'E-book',2000],
                     [2, 'Plants', 6000], [3, 'Pencil',  3000]])

product_pf = pd.DataFrame(data=products[1:,1:],index=products[1:,0 ],
                          columns=products[0,1:])
print(product_pf)

# Part 2 - Importing and cleaning CSV data
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
print(df.columns.tolist())

#Print information about the data:
print(df.info())
print(df.isna().sum())
print(df.duplicated())

# Remove rows
import pandas as pd
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
new_df = df.dropna()
print(new_df.to_string())

# Replace empty values
import pandas as pd
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
new_df = df.copy()
new_df["Calories"] = new_df["Calories"].fillna(130)

print(new_df)
print('new_df')

# Replace only for specified columns
import pandas as pd
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
#print.df = ("Calories")
new_df = df["Calories"].fillna(130)

# numeric_cols = df.select_dtypes(include="number").columns
# new_df = df.copy()
# new_df[numeric_cols] = new_df[numeric_cols].fillna(130)

# Calculating the mean and replacing any empty values
import pandas as pd

df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
print("Before cleaning:")
print(df["Calories"].isna().sum())
df["Calories"] = df["Calories"].fillna(130)
print("After cleaning:")
print(df["Calories"].isna().sum())
print(df)

# Calculate the median and use it to replace missing calories values
import pandas as pd
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
x = df["Calories"].median()
df["Calories"] = df["Calories"].fillna(x)
print(x)
print(df.to_string())

# Use the mode to replace missing calorie values
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
x = df["Calories"].mode()[0]
df["Calories"] = df["Calories"].fillna(x)
print("Mode:", x)
print(df.to_string())
print("Missing calories:", df["Calories"].isna().sum())

# Converting dates into the correct format
import pandas as pd
df = pd.read_csv("Dirty data", sep=None, engine="python")
df.columns = df.columns.str.strip()
df['Date'] = pd.to_datetime(df['Date'], format="mixed", errors="coerce")
print(df.to_string())

# Removing rows in the date column
df = df.dropna(subset=['Date'])
print(df.to_string())
print("Missing dates:", df["Date"].isna().sum())

# Replacing incorrect duration values
df.loc[7, 'Duration'] = 45

# Replace values higher than 120 to 120
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.loc[x, "Duration"] = 120

# Remove rows with incorrect data, with duration higher than 120
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True)

# Discover duplicated rows of data
print(df.duplicated())

# Removing duplicates in the dataset
df = df.drop_duplicates()
print(df.to_string())
print("Remaining duplicates:", df.duplicated().sum())





