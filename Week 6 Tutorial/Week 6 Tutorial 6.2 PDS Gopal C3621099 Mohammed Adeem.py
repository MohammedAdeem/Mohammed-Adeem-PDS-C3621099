# Step 1
import pandas as pd
try:
    df = pd.read_csv("missing_file.csv")
except FileNotFoundError:
    print("File does not exist.")

# Step 2
try:
    df = pd.read_csv("Week 6 data.csv")
except Exception as e:
    print("Something went wrong:", e)

# Step 3
import os
print(os.getcwd())

# Step 4
os.chdir("new_folder")
print(os.getcwd())
os.chdir("..")
from pathlib import Path
import pandas as pd
file_path = Path("Week 6 data.csv")
df = pd.read_csv(file_path)
print(df)

# Step 5: Data validation
df = pd.read_csv("Week 6 data.csv")
print(df.shape)
df.info()
print(df.isna().sum())
print(df.dtypes)

# Step 6
import json
data = {
    "user": {
        "name": "Alice",
        "scores": [80, 90, 85]
    }
}
print(pd.json_normalize(data))

# Step 7
import os
import pandas as pd
sample_data_path = "."
files = [os.path.join(sample_data_path, f) for f in os.listdir(sample_data_path) if
         f.endswith(".csv")]
dfs = [pd.read_csv(file) for file in files]

# Check if the dfs list is not empty before attempting to concatenate
if dfs:
    combined = pd.concat(dfs)
    print(combined)
else:
    print("No CSV files found in the directory to concatenate.")
