import numpy as np
import pandas as pd

df = pd.read_csv("raw_sales_data_cleaning_practice.csv")

# Number of rows and columns
print(df.shape)

# Dataset information
df.info()

# Statistical summary
print(df.describe(include="all"))

# Column names
print(df.columns)

# First 5 rows
print(df.head())

# Check missing values
print(df.isnull().sum())

# Fill missing customer names
df["Customer_Name"] = df["Customer_Name"].fillna("Unknown")

# Fill missing city
df["City"] = df["City"].fillna("Unknown")

# Check missing values again
print(df.isnull().sum())

# Check duplicate records
print(df.duplicated().sum())

# Remove exact duplicate records
df = df.drop_duplicates()

# Check again
print(df.duplicated().sum())