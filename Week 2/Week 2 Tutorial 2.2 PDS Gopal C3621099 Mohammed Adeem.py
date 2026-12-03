# Case study

# Data for 5 student records for 4 assessments
import numpy as np

# Student performance analytics dataset
scores = np.array([
    [55, 62, 71, 68],
    [78, 85, 88, 90],
    [45, 50, 48, 52],
    [90, 92, 94, 96],
    [60, 65, 70, 75]
])
print(scores.shape)

# Task 1
# Shape of array
print(scores.shape)
# How many students are there?
5
# How many assessments are there?
4

# Task 2

# Calculate average score per student
row_means = scores.mean(axis=1)
print(row_means)

# Calculate average score per assessment
column_means = scores.mean(axis=0)
print(column_means)

# Task 3
passed = (scores >= 10).all(axis=1)
print(passed)

# Which students passed
print(np.where(passed)[0] + 1)

# Number of students
print(scores.shape[0])

# Task 4: Who got distinctions
high_performers = scores >= 70

print(np.where(high_performers)[0] + 1)

print(scores[high_performers])

# Task 5: Normalisation
normalised = (scores - scores.min()) / (scores.max() - scores.min())

print(normalised)

#Task 6: Data filtering
average = scores.mean()
above_average = scores[scores > average]
print(above_average)
print(len(above_average))

# Task 7
# Why is NumPy more suitable than Python lists here?
# NumPy is more compact because it can store elements of the same data type, making
# it more suitable for multidimensional arrays.

# Q2: Which task would be hardest without NumPy?
# Normalisation and calculating means individually in a bigger dataset.