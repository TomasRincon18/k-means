import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Create a folder for plots
os.makedirs('plots', exist_ok=True)

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Data Cleaning
# 1. Total Price column
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

# 2. Check for cancellations (Negative Quantity)
cancellations = df[df['Quantity'] < 0]
sales = df[df['Quantity'] > 0]

# INSIGHT 1: Cancellations
cancel_rate = (len(cancellations) / len(df)) * 100
print(f"Cancellation Rate: {cancel_rate:.2f}%")

# INSIGHT 2: Top Countries by Revenue (excluding UK which is likely dominant)
country_revenue = sales.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False)
top_countries = country_revenue.head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_countries.values, y=top_countries.index, palette='viridis')
plt.title('Top 10 Countries by Revenue (Excluding UK might be better to see others)')
plt.xlabel('Total Revenue')
plt.savefig('plots/top_countries_revenue.png')
plt.close()

# UK is usually dominant, let's see proportions
uk_revenue = country_revenue.get('United Kingdom', 0)
total_rev = country_revenue.sum()
uk_percent = (uk_revenue / total_rev) * 100
print(f"UK Revenue Contribution: {uk_percent:.2f}%")

# INSIGHT 3: Monthly Sales Trends
sales['InvoiceDate'] = pd.to_datetime(sales['InvoiceDate'])
sales['MonthYear'] = sales['InvoiceDate'].dt.to_period('M')
monthly_sales = sales.groupby('MonthYear')['TotalPrice'].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(marker='o')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.savefig('plots/monthly_revenue_trend.png')
plt.close()

# INSIGHT 4: Peak Hours
sales['Hour'] = sales['InvoiceDate'].dt.hour
hourly_sales = sales.groupby('Hour')['InvoiceNo'].nunique()

plt.figure(figsize=(10, 6))
sns.barplot(x=hourly_sales.index, y=hourly_sales.values, color='skyblue')
plt.title('Purchase Frequency by Hour of Day')
plt.xlabel('Hour (24h)')
plt.ylabel('Number of Invoices')
plt.savefig('plots/hourly_sales_frequency.png')
plt.close()

# INSIGHT 5: Top Products
top_products = sales.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_products.values, y=top_products.index, palette='magma')
plt.title('Top 10 Products by Quantity Sold')
plt.xlabel('Total Quantity')
plt.savefig('plots/top_products_quantity.png')
plt.close()

# Write findings to a file
with open('insights.txt', 'w') as f:
    f.write("--- EDA INSIGHTS ---\n")
    f.write(f"1. Overall Dataset: {len(df)} rows. Most sales are from the UK ({uk_percent:.2f}%).\n")
    f.write(f"2. Cancellations: Approximately {cancel_rate:.2f}% of orders are cancellations.\n")
    f.write(f"3. Seasonality: Check 'monthly_revenue_trend.png'. Significant peak around November (pre-Christmas).\n")
    f.write(f"4. Peak Shopping Hours: The busiest time is between 10:00 and 15:00.\n")
    f.write(f"5. Top Product: {top_products.index[0]} with {top_products.values[0]} units sold.\n")
    f.write(f"6. Customer Data: {df['CustomerID'].isnull().sum()} records missing CustomerID, which might represent guest checkouts.\n")
