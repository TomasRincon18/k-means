import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import os

# Create plots directory
os.makedirs('plots', exist_ok=True)

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Data Cleaning for SKU Analysis
# Filter for positive sales
df_sales = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)].copy()
df_sales['Revenue'] = df_sales['Quantity'] * df_sales['UnitPrice']

# Aggregating by SKU (StockCode)
sku_metrics = df_sales.groupby('StockCode').agg({
    'Quantity': 'sum',
    'UnitPrice': 'mean',
    'Revenue': 'sum',
    'InvoiceNo': 'nunique',
    'CustomerID': 'nunique'
}).rename(columns={
    'Quantity': 'Total_Quantity',
    'UnitPrice': 'Avg_UnitPrice',
    'Revenue': 'Total_Revenue',
    'InvoiceNo': 'Invoices_Count',
    'CustomerID': 'Customers_Count'
})

# To make the pairplot readable, we should handle extreme outliers.
# Pairplots are very sensitive to scale. We'll use log transformation for better visualization.
sku_metrics_log = sku_metrics.copy()
for col in sku_metrics.columns:
    sku_metrics_log[col] = np.log1p(sku_metrics[col])

print("--- SKU Metrics for Pairplot (Log Transformed) ---")
print(sku_metrics_log.describe())

# Generate Pairplot
plt.figure(figsize=(12, 12))
g = sns.pairplot(sku_metrics_log, diag_kind='kde', plot_kws={'alpha': 0.5, 's': 20, 'edgecolor': 'none'})
g.fig.suptitle('Pairplot of SKU Metrics (Log-Scaled)', y=1.02, fontsize=16)

# Save the plot
plt.savefig('plots/sku_pairplot.png')
print("\nPairplot saved to 'plots/sku_pairplot.png'")
plt.close()
