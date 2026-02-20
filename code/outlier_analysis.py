import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create plots directory if it doesn't exist
os.makedirs('plots', exist_ok=True)

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# 1. Transaction Level Outliers (Quantity and UnitPrice)
# We calculate outliers using IQR (Interquartile Range)
def get_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers, lower_bound, upper_bound

print("--- Transaction Level Outliers ---")
q_outliers, q_low, q_up = get_outliers_iqr(df, 'Quantity')
p_outliers, p_low, p_up = get_outliers_iqr(df, 'UnitPrice')

print(f"Quantity Range: [{q_low}, {q_up}] | Outliers found: {len(q_outliers)}")
print(f"UnitPrice Range: [{p_low}, {p_up}] | Outliers found: {len(p_outliers)}")

# 2. RFM Level Outliers (Crucial for K-Means)
df_clean = df.dropna(subset=['CustomerID'])
df_clean = df_clean[(df_clean['Quantity'] > 0) & (df_clean['UnitPrice'] > 0)]
df_clean['Revenue'] = df_clean['Quantity'] * df_clean['UnitPrice']

current_date = df_clean['InvoiceDate'].max() + pd.Timedelta(days=1)
rfm = df_clean.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (current_date - x.max()).days,
    'InvoiceNo': 'nunique',
    'Revenue': 'sum'
}).rename(columns={'InvoiceDate': 'Recency', 'InvoiceNo': 'Frequency', 'Revenue': 'Monetary'})

print("\n--- RFM Level Outliers (by Customer) ---")
for col in rfm.columns:
    outliers, low, up = get_outliers_iqr(rfm, col)
    print(f"{col}: [{low:.2f}, {up:.2f}] | Outliers found: {len(outliers)}")

# Visual Analysis - Boxplots
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
sns.boxplot(y=rfm['Recency'], color='skyblue')
plt.title('Recency Outliers')

plt.subplot(1, 3, 2)
sns.boxplot(y=rfm['Frequency'], color='lightgreen')
plt.title('Frequency Outliers')

plt.subplot(1, 3, 3)
sns.boxplot(y=rfm['Monetary'], color='salmon')
plt.title('Monetary Outliers')

plt.tight_layout()
plt.savefig('plots/rfm_outliers_boxplot.png')
plt.close()

# Show the 'Top' outliers (the whales)
print("\n--- Top 10 'Whale' Customers (Monetary) ---")
print(rfm.sort_values('Monetary', ascending=False).head(10))

# Descriptive statistics of the extreme values
print("\n--- Extreme Value Stats ---")
print(f"Max Quantity: {df['Quantity'].max()}")
print(f"Min Quantity (Cancellations): {df['Quantity'].min()}")
print(f"Max UnitPrice: {df['UnitPrice'].max()}")
print(f"Max Monetary: {rfm['Monetary'].max()}")
