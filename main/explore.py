
# ISM2411 Lab 13: First DataFrame - Retail Sales Explorer
# Name: Logan Munn

# Reflection Questions:
# 1. A boolean filter checks whether rows meet a specific condition. It returns only the rows where the condition is True.
# 2. df["revenue"] selects one column as a Series. df[["revenue"]] selects one column as a DataFrame.This distinction matters when a function requires a DataFrame.
# 3. Pandas can quickly organize, filter, and analyze large amounts of data without manually calculating everything like in Excel.


import pandas as pd


# Exercise 1: Load it

df = pd.read_csv('data/retail_sales.csv')

print("EXERCISE 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# Exercise 2: Filter by region

print("EXERCISE 2")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())


# Exercise 3: Top 5 by revenue

print("EXERCISE 3")

top_five = df.sort_values('revenue', ascending=False).head(5)

print(top_five)


# Exercise 4: Two-condition filter

print("EXERCISE 4")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())


# Exercise 5: A new column

print("EXERCISE 5")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())


# Exercise 6: Unique values

print("EXERCISE 6")

print(df['region'].unique())
print(df['region'].value_counts())


# Exercise 7: Select columns

print("EXERCISE 7")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)


# Exercise 8: Save

print("EXERCISE 8")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully!")
