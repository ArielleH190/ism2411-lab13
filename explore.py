# Reflection Questions
# 1. A boolean filter serves as a ditigal check that goes through each row with a specific true or false condition, and keeping the rows that met the condition. 
# 2. df["revenue"] is a pandas Series whereas df[["revenue"]] is a pandas DataFrame. The disctinction is importmat because it matters when passing data from machine to learning models especially when it specifically requires a 2D table structure versus a 1D series.
# 3. The most compelling reason to use pandas over Excel is that due to the automation and scalability, pandas is able to handle the massive file instantly and is able to automate this cimplex data within seconds.


import pandas as pd

print("--- Exercise 1 ---")

df = pd.read_csv('data/retail_sales.csv')
print("Head:")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data Types:\n", df.dtypes)

print ("--- Exercise 2 ---")

south = df[df['region'] == 'South']
print("South row count:", len(south))
print("South head:\n", south.head())

print("--- Exercise 3 ---")

top_revenue = df.sort_values('revenue', ascending=False).head(5)
print(top_revenue)

print("--- Exercise 4 ---")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("Big South row count:", len(big_south))
print("Big South head:\n", big_south.head())

print("--- Exercise 5 ---")

df['per_unit'] = df['revenue'] / df['quantity']
print("Head with per_unit:\n", df.head())
print("Mean per-unit price:", df['per_unit'].mean())

print("--- Exercise 6 ---")

print("Unique regions:", df['region'].unique())
print("Region value counts:\n", df['region'].value_counts())

print("--- Exercise 7 ---")

subset_df = df[['region', 'product', 'revenue']]
print("Subset shape:", subset_df.shape)

print("--- Exercise 8 ---")

df.to_csv('data/explored.csv', index=False)
print("File successfully saved to data/explored.csv")