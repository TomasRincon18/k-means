import pandas as pd
import numpy as np

# Load the dataset
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Separate missing and non-missing CustomerIDs
missing_cid = df[df['CustomerID'].isnull()]
present_cid = df[df['CustomerID'].notnull()]

print(f"Total rows: {len(df)}")
print(f"Rows with CustomerID: {len(present_cid)}")
print(f"Rows without CustomerID: {len(missing_cid)}")

# Compare Average UnitPrice and Quantity
print("\n--- Statistics Comparison (Mean) ---")
print("With CustomerID:")
print(present_cid[['Quantity', 'UnitPrice']].describe().loc['mean'])
print("\nWithout CustomerID:")
print(missing_cid[['Quantity', 'UnitPrice']].describe().loc['mean'])

# Compare Revenue distribution
present_cid['Revenue'] = present_cid['Quantity'] * present_cid['UnitPrice']
missing_cid['Revenue'] = missing_cid['Quantity'] * missing_cid['UnitPrice']

print(f"\nRevenue with CustomerID: {present_cid['Revenue'].sum():.2f}")
print(f"Revenue without CustomerID: {missing_cid['Revenue'].sum():.2f}")

# Check Countries
print("\n--- Top Countries without CustomerID ---")
print(missing_cid['Country'].value_counts().head(5))

# Check if InvoiceNo is shared
shared_invoices = set(present_cid['InvoiceNo']).intersection(set(missing_cid['InvoiceNo']))
print(f"\nShared InvoiceNo between both groups: {len(shared_invoices)}")
