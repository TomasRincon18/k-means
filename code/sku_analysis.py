import pandas as pd

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# 1. Total Unique SKUs (StockCode)
total_skus = df['StockCode'].nunique()

# 2. Top 10 SKUs by Sales Volume (Quantity)
# Filter positive quantities only for sales analysis
sales_df = df[df['Quantity'] > 0]
top_skus_volume = sales_df.groupby(['StockCode', 'Description'])['Quantity'].sum().sort_values(ascending=False).head(10)

# 3. Top 10 SKUs by Revenue
df['Revenue'] = df['Quantity'] * df['UnitPrice']
top_skus_revenue = df[df['Quantity'] > 0].groupby(['StockCode', 'Description'])['Revenue'].sum().sort_values(ascending=False).head(10)

# 4. Identification of non-product SKUs (Common in this dataset)
# Often codes like 'POST', 'DOT', 'M', 'BANK CHARGES' are service/fee SKUs
service_codes = ['POST', 'DOT', 'M', 'BANK CHARGES', 'AMAZONFEE', 'S', 'D']
service_skus = df[df['StockCode'].isin(service_codes)]['StockCode'].unique()

print(f"--- SKU Analysis ---")
print(f"Total Unique SKUs: {total_skus}")
print(f"Service/Fee SKUs detected: {list(service_skus)}")

print("\n--- Top 10 SKUs by Quantity Sold ---")
print(top_skus_volume)

print("\n--- Top 10 SKUs by Revenue Generated ---")
print(top_skus_revenue)

# Save summary
with open('sku_analysis.txt', 'w') as f:
    f.write(f"Total Unique SKUs: {total_skus}\n")
    f.write("\nTop 10 by Volume:\n")
    f.write(str(top_skus_volume))
    f.write("\n\nTop 10 by Revenue:\n")
    f.write(str(top_skus_revenue))
