import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect('data/processed/ecommerce.db')

# Read cleaned data
df = pd.read_sql_query("SELECT * FROM transactions_cleaned", connection)

# Export to CSV
df.to_csv('outputs/cleaned_data_for_powerbi.csv', index=False)

print("✅ Data exported successfully!")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: outputs/cleaned_data_for_powerbi.csv")

connection.close()