import pandas as pd

data = pd.read_csv("data.csv")

print(data.head())

print(data.info())

data = data.drop_duplicates()

print("Cleaned Data:")
print(data.head())