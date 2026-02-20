import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Data Cleaning
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df = df.dropna(subset=['CustomerID'])
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# RFM Analysis
# Recency: Days since last purchase
# Frequency: Number of unique invoices
# Monetary: Total revenue from customer

current_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (current_date - x.max()).days,
    'InvoiceNo': 'nunique',
    'TotalPrice': 'sum'
})

rfm.rename(columns={
    'InvoiceDate': 'Recency',
    'InvoiceNo': 'Frequency',
    'TotalPrice': 'Monetary'
}, inplace=True)

print("--- RFM Summary ---")
print(rfm.describe())

# Correlations
plt.figure(figsize=(8, 6))
sns.heatmap(rfm.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation between Recency, Frequency, and Monetary')
plt.savefig('plots/rfm_correlation.png')
plt.close()

# Save RFM summary
with open('rfm_insights.txt', 'w') as f:
    f.write("--- RFM INSIGHTS ---\n")
    f.write(str(rfm.describe()))
    f.write("\n\nCorrelation Matrix:\n")
    f.write(str(rfm.corr()))
