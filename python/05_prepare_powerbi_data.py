import pandas as pd
from datetime import datetime

print("📊 Preparing data for Power BI...")

# Load cleaned data
df = pd.read_csv('outputs/cleaned_data_for_powerbi.csv')

# Convert InvoiceDate to proper datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Create additional columns for Power BI
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['MonthName'] = df['InvoiceDate'].dt.strftime('%B')
df['YearMonth'] = df['InvoiceDate'].dt.strftime('%Y-%m')
df['Quarter'] = 'Q' + df['InvoiceDate'].dt.quarter.astype(str)
df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
df['WeekNumber'] = df['InvoiceDate'].dt.isocalendar().week

# Format currency columns
df['Revenue'] = df['Revenue'].round(2)
df['UnitPrice'] = df['UnitPrice'].round(2)

# Save as Excel (Power BI handles Excel better)
output_file = 'outputs/ecommerce_dashboard_data.xlsx'
df.to_excel(output_file, index=False, sheet_name='Data')

print(f"✅ Data prepared successfully!")
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: {output_file}")