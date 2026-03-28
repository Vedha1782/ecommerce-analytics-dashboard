import sqlite3

connection = sqlite3.connect('data/processed/ecommerce.db')
cursor = connection.cursor()

print("Creating cleaned dataset...")

# Drop old table if exists
cursor.execute("DROP TABLE IF EXISTS transactions_cleaned")

# Create cleaned table
cursor.execute("""
    CREATE TABLE transactions_cleaned AS
    SELECT 
        InvoiceNo,
        StockCode,
        Description,
        Quantity,
        InvoiceDate,
        UnitPrice,
        CustomerID,
        Country,
        (Quantity * UnitPrice) as Revenue
    FROM transactions
    WHERE 
        CustomerID IS NOT NULL
        AND Quantity > 0
        AND UnitPrice > 0
        AND InvoiceNo NOT LIKE 'C%'
""")

connection.commit()

# Verify
cursor.execute("SELECT COUNT(*) FROM transactions_cleaned")
count = cursor.fetchone()[0]

print(f"✅ SUCCESS!")
print(f"Cleaned records created: {count:,}")

connection.close()