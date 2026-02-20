import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Basic exploration
print("--- Dataset Info ---")
print(df.info())

print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Unique Values ---")
print(df.nunique())

print("\n--- Descriptive Statistics ---")
print(df.describe())

# Save basic stats to a text file for quick reference
with open('eda_summary.txt', 'w') as f:
    f.write("--- Dataset Info ---\n")
    df.info(buf=f)
    f.write("\n--- Missing Values ---\n")
    f.write(str(df.isnull().sum()))
    f.write("\n--- Descriptive Statistics ---\n")
    f.write(str(df.describe()))
