import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

# Create plots directory
os.makedirs('plots', exist_ok=True)

# 1. DATA PREPARATION (RFM)
print("--- Preparando datos (RFM) ---")
file_path = 'datasets/Online Retail.xlsx'
df = pd.read_excel(file_path)

# Cleaning
df = df.dropna(subset=['CustomerID'])
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# RFM Calculation
current_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (current_date - x.max()).days,
    'InvoiceNo': 'nunique',
    'TotalPrice': 'sum'
}).rename(columns={'InvoiceDate': 'Recency', 'InvoiceNo': 'Frequency', 'TotalPrice': 'Monetary'})

# 2. HANDLING SKEWNESS & SCALING
# Log transformation to handle outliers and skewness (crucial for K-Means distance calculation)
rfm_log = np.log1p(rfm)

# Scaling (Standardization: mean=0, std=1)
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm_log)
rfm_scaled_df = pd.DataFrame(rfm_scaled, index=rfm.index, columns=rfm.columns)

# 3. FINDING OPTIMAL K (ELBOW METHOD)
print("--- Ejecutando Método del Codo ---")
inertia = []
K_range = range(1, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    inertia.append(kmeans.inertia_)

plt.figure(figsize=(10, 6))
plt.plot(K_range, inertia, 'bx-')
plt.xlabel('Número de Clusters (k)')
plt.ylabel('Inercia (Suma de errores cuadrados)')
plt.title('Método del Codo para encontrar el K óptimo')
plt.savefig('plots/kmeans_elbow_method.png')
plt.close()

# 4. TRAINING FINAL MODEL (Let's assume K=4 based on typical Online Retail analysis)
k_optimo = 4
kmeans_final = KMeans(n_clusters=k_optimo, random_state=42, n_init=10)
rfm['Cluster'] = kmeans_final.fit_transform(rfm_scaled).argmax(axis=1) # Note: we use labels_ usually
rfm['Cluster'] = kmeans_final.labels_

# 5. ANALYSIS OF CLUSTERS
cluster_avg = rfm.groupby('Cluster').agg({
    'Recency': 'mean',
    'Frequency': 'mean',
    'Monetary': ['mean', 'count']
}).round(2)

print("\n--- Perfil promedio de los Clusters ---")
print(cluster_avg)

# Visualizing Clusters (Recency vs Monetary)
plt.figure(figsize=(10, 8))
sns.scatterplot(data=rfm, x='Recency', y='Monetary', hue='Cluster', palette='viridis', alpha=0.6)
plt.yscale('log') # Use log scale for visibility
plt.title(f'Segmentación de Clientes (K={k_optimo})')
plt.savefig('plots/kmeans_clusters_visual.png')
plt.close()

# Output metrics for explanation
with open('kmeans_results.txt', 'w') as f:
    f.write(f"K-Means Results (K={k_optimo})\n")
    f.write(f"Final Inertia: {kmeans_final.inertia_:.2f}\n")
    f.write("\nCluster Profiles:\n")
    f.write(str(cluster_avg))
