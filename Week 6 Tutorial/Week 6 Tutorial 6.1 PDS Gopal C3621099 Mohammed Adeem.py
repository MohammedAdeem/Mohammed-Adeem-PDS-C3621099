# Step 1: Open files
file1 = open("MyFile1.txt", "r")
file2 = open("MyFile2.txt","w+")
# Close the files
file1.close()
file2.close()

# Step 2
with open("MyFile1.txt", "r") as f:
    data = f.read()
    print(data)

# Step 3
# Program to show various ways to read and write data in a file.
file1 = open("myfile.txt","w")
L = ["This is Delhi \n","This is Paris \n","This is London \n"]

# \n indicates end of Line
file1.write("Hello \n")
file1.writelines(L)
file1.close() #to change file access modes

file1 = open("myfile.txt","r+")

print("Output of Read function is ")
print(file1.read())
print()

# seek(n) takes the file handle to the nth
# byte from the beginning.
file1.seek(0)

print("Output of Readline function is ")
print(file1.readline())
print()

file1.seek(0)
# To show difference between read and readline
print("Output of Read(9) function is ")
print(file1.read(9))
print()

file1.seek(0)
print("Output of Readline(9) function is ")
print(file1.readline(9))

file1.seek(0)
# readlines function
print("Output of Readlines function is ")
print(file1.readlines())
print()
file1.close()

# Step 4
# Python program to illustrate
# Append vs write mode
file1 = open("myfile.txt","w")
L = ["This is Delhi \n","This is Paris \n","This is London \n"]
file1.writelines(L)
file1.close()

# Append-adds at last
file1 = open("myfile.txt","a")#append mode
file1.write("Today \n")
file1.close()

file1 = open("myfile.txt","r")
print("Output of Readlines after appending")
print(file1.readlines())
print()
file1.close()

# Write-Overwrites
file1 = open("myfile.txt","w")#write mode
file1.write("Tomorrow \n")
file1.close()

file1 = open("myfile.txt","r")
print("Output of Readlines after writing")
print(file1.readlines())
print()
file1.close()

# Step 5
import pandas as pd
df = pd.read_csv("Week 6 data.csv")
df.to_csv("exported_data.csv")
print(df.head())

# Step 6: Reading CSV file
df = pd.read_csv('exported_data.csv', index_col=0)
print(df)

# Step 7: New file called data.xlsx will appear
df.to_excel('data.xlsx')

# Step 8
df = pd.read_excel('data.xlsx', index_col=0)
print(df)

# Step 9: New file called data-columns.json will appear
df = pd.read_excel("data.xlsx", index_col=0)
df.to_json('data-columns.json')

# Step 10: New file called data-index.json will appear
df.to_json('data-index.json', orient='index')