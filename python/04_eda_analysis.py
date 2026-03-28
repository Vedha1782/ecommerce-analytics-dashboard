import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 6)

print("=" * 60)
print("ECOMMERCE EDA ANALYSIS")
print("=" * 60)

# ===== LOAD DATA =====
print("\n📥 Loading cleaned data...")
df = pd.read_csv('outputs/cleaned_data_for_powerbi.csv')

print(f"✓ Dataset loaded: {df.shape[0]:,} rows, {df.shape[1]} columns")

# ===== BASIC STATISTICS =====
print(f"\n=== BASIC STATISTICS ===")
print(f"Date Range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
print(f"Average Order Value: ${df.groupby('InvoiceNo')['Revenue'].sum().mean():,.2f}")
print(f"Number of Customers: {df['CustomerID'].nunique()}")
print(f"Number of Products: {df['StockCode'].nunique()}")
print(f"Number of Countries: {df['Country'].nunique()}")

# ===== CONVERT DATE TO DATETIME =====
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['YearMonth'] = df['InvoiceDate'].dt.to_period('M')

# ===== 1. REVENUE TREND =====
print("\n📈 Creating revenue trend chart...")
monthly_revenue = df.groupby('YearMonth')['Revenue'].sum().reset_index()
monthly_revenue['YearMonth'] = monthly_revenue['YearMonth'].astype(str)

plt.figure(figsize=(14, 6))
plt.plot(monthly_revenue['YearMonth'], monthly_revenue['Revenue'], marker='o', linewidth=2, markersize=5)
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/01_monthly_revenue_trend.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 01_monthly_revenue_trend.png")
plt.close()

# ===== 2. TOP 15 PRODUCTS =====
print("\n🏆 Creating top products chart...")
top_products = df.groupby('Description').agg({
    'Revenue': 'sum',
    'Quantity': 'sum',
    'InvoiceNo': 'nunique'
}).reset_index()
top_products.columns = ['Product', 'Revenue', 'Quantity', 'Orders']
top_products = top_products.sort_values('Revenue', ascending=False).head(15)

plt.figure(figsize=(12, 8))
sns.barplot(data=top_products, y='Product', x='Revenue', palette='viridis')
plt.title('Top 15 Products by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Revenue ($)')
plt.tight_layout()
plt.savefig('outputs/02_top_products.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 02_top_products.png")
plt.close()

# ===== 3. CUSTOMER ANALYSIS =====
print("\n👥 Creating customer analysis charts...")
customer_stats = df.groupby('CustomerID').agg({
    'Revenue': 'sum',
    'InvoiceNo': 'nunique',
    'Quantity': 'sum'
}).reset_index()
customer_stats.columns = ['CustomerID', 'Total_Revenue', 'Num_Orders', 'Total_Items']

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(customer_stats['Total_Revenue'], bins=50, edgecolor='black', color='skyblue')
axes[0].set_title('Distribution of Customer Spending', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Total Revenue ($)')
axes[0].set_ylabel('Number of Customers')

axes[1].hist(customer_stats['Num_Orders'], bins=30, edgecolor='black', color='lightcoral')
axes[1].set_title('Distribution of Purchase Frequency', fontsize=12, fontweight='bold')
axes[1].set_xlabel('Number of Orders')
axes[1].set_ylabel('Number of Customers')

plt.tight_layout()
plt.savefig('outputs/03_customer_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 03_customer_distribution.png")
plt.close()

# ===== 4. REVENUE BY COUNTRY =====
print("\n🌍 Creating revenue by country chart...")
country_revenue = df.groupby('Country').agg({
    'Revenue': 'sum',
    'CustomerID': 'nunique'
}).reset_index()
country_revenue.columns = ['Country', 'Revenue', 'Customers']
country_revenue = country_revenue.sort_values('Revenue', ascending=False).head(15)

plt.figure(figsize=(12, 8))
sns.barplot(data=country_revenue, y='Country', x='Revenue', palette='coolwarm')
plt.title('Top 15 Countries by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Revenue ($)')
plt.tight_layout()
plt.savefig('outputs/04_revenue_by_country.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 04_revenue_by_country.png")
plt.close()

# ===== 5. QUANTITY DISTRIBUTION =====
print("\n📦 Creating quantity distribution chart...")
plt.figure(figsize=(12, 5))
plt.hist(df['Quantity'], bins=50, edgecolor='black', color='lightgreen')
plt.title('Distribution of Quantity per Transaction', fontsize=14, fontweight='bold')
plt.xlabel('Quantity')
plt.ylabel('Frequency')
plt.xlim(0, 100)
plt.tight_layout()
plt.savefig('outputs/05_quantity_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 05_quantity_distribution.png")
plt.close()

# ===== 6. SAVE SUMMARY STATISTICS =====
print("\n📊 Saving summary statistics...")
summary_stats = {
    'Total Revenue': f"${df['Revenue'].sum():,.2f}",
    'Total Orders': df['InvoiceNo'].nunique(),
    'Total Customers': df['CustomerID'].nunique(),
    'Total Products': df['StockCode'].nunique(),
    'Total Countries': df['Country'].nunique(),
    'Avg Order Value': f"${df.groupby('InvoiceNo')['Revenue'].sum().mean():,.2f}",
    'Avg Customer Lifetime Value': f"${customer_stats['Total_Revenue'].mean():,.2f}",
    'Avg Items per Transaction': f"{df['Quantity'].mean():.2f}",
}

# Save to file
with open('outputs/summary_statistics.txt', 'w') as f:
    f.write("=" * 60 + "\n")
    f.write("ECOMMERCE ANALYTICS - SUMMARY STATISTICS\n")
    f.write("=" * 60 + "\n\n")
    for key, value in summary_stats.items():
        f.write(f"{key:.<40} {value}\n")

print("✓ Saved: summary_statistics.txt")

# ===== PRINT SUMMARY =====
print("\n" + "=" * 60)
print("✅ ANALYSIS COMPLETE!")
print("=" * 60)
print(f"\nGenerated {5} visualizations:")
print("  1. Monthly Revenue Trend")
print("  2. Top 15 Products by Revenue")
print("  3. Customer Distribution Analysis")
print("  4. Top 15 Countries by Revenue")
print("  5. Quantity Distribution")
print("\nAll files saved to: outputs/")
print("=" * 60)