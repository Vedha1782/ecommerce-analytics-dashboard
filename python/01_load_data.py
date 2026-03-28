import pandas as pd
import sqlite3
import os

print("=" * 60)
print("ECOMMERCE DATA LOADING SCRIPT")
print("=" * 60)

# Check if dataset exists
csv_path = 'data/raw/online_retail.csv'

if not os.path.exists(csv_path):
    print(f"\n❌ ERROR: Dataset not found at {csv_path}")
    print("Please make sure your CSV file is in: data/raw/ folder")
    exit()

print(f"\n✓ Found dataset at: {csv_path}")

# Step 1: Read CSV file
print("\n📥 Step 1: Reading CSV file...")
try:
    df = pd.read_csv(csv_path)
    print(f"✓ Dataset loaded successfully!")
    print(f"  Rows: {df.shape[0]:,}")
    print(f"  Columns: {df.shape[1]}")
except Exception as e:
    print(f"❌ Error reading CSV: {e}")
    exit()

# Step 2: Show data preview
print(f"\n📋 Data Preview:")
print(df.head())

print(f"\n📊 Column Information:")
print(df.dtypes)

# Step 3: Create database
print(f"\n💾 Step 2: Creating SQLite database...")
db_path = 'data/processed/ecommerce.db'

# Create directory if it doesn't exist
os.makedirs('data/processed', exist_ok=True)

try:
    connection = sqlite3.connect(db_path)
    print(f"✓ Database created at: {db_path}")
except Exception as e:
    print(f"❌ Error creating database: {e}")
    exit()

# Step 4: Load data into database
print(f"\n📤 Step 3: Loading data into database...")
try:
    df.to_sql('transactions', connection, if_exists='replace', index=False)
    print(f"✓ Data loaded into 'transactions' table")
    print(f"  Total records: {len(df):,}")
except Exception as e:
    print(f"❌ Error loading data: {e}")
    connection.close()
    exit()

connection.close()

print("\n" + "=" * 60)
print("✅ SUCCESS! Database is ready for analysis")
print("=" * 60)
print(f"\nNext steps:")
print(f"1. Open data/processed/ecommerce.db in SQLite")
print(f"2. Run SQL queries from sql/ folder")
print(f"3. Proceed to Phase 1.4: Data Cleaning")