# Exploratory Data Analysis - Online Retail Dataset

## 1. Overview
- **Dataset Size**: 541,909 transactions.
- **Geographic Reach**: Transactions from 38 countries, with the **United Kingdom** contributing **84.58%** of total revenue.
- **Customer Base**: 4,338 unique identified customers. However, ~25% of transactions have no `CustomerID` (guest checkouts).

## 2. Key Insights
- **Seasonality**: Sales show a strong upward trend arriving at the end of the year, peaking in **November**. This is consistent with holiday season preparations.
- **Cancellations**: Approximately **1.96%** of transactions are cancellations or returns (negative quantities).
- **Peak Hours**: The most active shopping window is between **10:00 AM and 3:00 PM**, with a sharp drop after 5:00 PM.
- **Product Insights**: The top product by volume is "PAPER CRAFT, LITTLE BIRDIE" (80,995 units), though this was driven by a single massive transaction.
- **Revenue Concentration**: There is a high variance in customer spending. While the average spend is ~£2,054, some customers spend up to **£280,000**.

## 3. Visualizations Generated
- `plots/top_countries_revenue.png`: Shows revenue distribution by country.
- `plots/monthly_revenue_trend.png`: Visualizes sales growth over time.
- `plots/hourly_sales_frequency.png`: Identifies the busiest times of day.
- `plots/top_products_quantity.png`: Lists top-selling items.
- `plots/rfm_correlation.png`: Correlation matrix for Recency, Frequency, and Monetary value.

## 4. Next Steps for K-Means
Based on the RFM analysis, the data is well-suited for customer segmentation. The presence of high-value outliers suggests that log-transformation or scaling will be necessary before applying K-Means.
