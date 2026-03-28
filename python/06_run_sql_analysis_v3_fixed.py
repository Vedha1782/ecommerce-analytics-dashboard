import sqlite3

# Connect to database
conn = sqlite3.connect('data/processed/ecommerce.db')
cursor = conn.cursor()

print("=" * 70)
print("ECOMMERCE RFM ANALYSIS - CUSTOMER SEGMENTATION")
print("=" * 70)

# ===== DROP OLD TABLES =====
print("\n🔄 Preparing database...")
cursor.execute("DROP TABLE IF EXISTS rfm_metrics;")
cursor.execute("DROP TABLE IF EXISTS rfm_scores;")
cursor.execute("DROP TABLE IF EXISTS rfm_segments;")
conn.commit()
print("✅ Old tables dropped")

# ===== CREATE RFM METRICS =====
print("\n📊 Creating RFM Metrics...")
cursor.execute("""
    CREATE TABLE rfm_metrics AS
    SELECT 
        CustomerID,
        MAX(InvoiceDate) as LastPurchaseDate,
        CAST(
            JULIANDAY((SELECT MAX(InvoiceDate) FROM transactions_cleaned)) -
            JULIANDAY(MAX(InvoiceDate))
        AS INTEGER) as Recency_Days,
        COUNT(DISTINCT InvoiceNo) as Frequency,
        ROUND(SUM(Revenue), 2) as Monetary
    FROM transactions_cleaned
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID;
""")
conn.commit()
print("✅ RFM Metrics table created")

# ===== CREATE RFM SCORES =====
print("\n⭐ Creating RFM Scores...")
cursor.execute("""
    CREATE TABLE rfm_scores AS
    SELECT 
        CustomerID,
        Recency_Days,
        Frequency,
        Monetary,
        CASE 
            WHEN Recency_Days <= 30 THEN 5
            WHEN Recency_Days <= 90 THEN 4
            WHEN Recency_Days <= 180 THEN 3
            WHEN Recency_Days <= 360 THEN 2
            ELSE 1
        END as R_Score,
        CASE 
            WHEN Frequency >= 10 THEN 5
            WHEN Frequency >= 5 THEN 4
            WHEN Frequency >= 3 THEN 3
            WHEN Frequency >= 2 THEN 2
            ELSE 1
        END as F_Score,
        CASE 
            WHEN Monetary >= 5000 THEN 5
            WHEN Monetary >= 2000 THEN 4
            WHEN Monetary >= 500 THEN 3
            WHEN Monetary >= 100 THEN 2
            ELSE 1
        END as M_Score
    FROM rfm_metrics;
""")
conn.commit()
print("✅ RFM Scores table created")

# ===== CREATE RFM SEGMENTS =====
print("\n🎯 Creating Customer Segments...")
cursor.execute("""
    CREATE TABLE rfm_segments AS
    SELECT 
        CustomerID,
        Monetary,
        Frequency,
        Recency_Days,
        R_Score,
        F_Score,
        M_Score,
        CASE 
            WHEN R_Score >= 4 AND F_Score >= 4 AND M_Score >= 4 THEN 'Champions'
            WHEN R_Score >= 3 AND F_Score >= 3 AND M_Score >= 3 THEN 'Loyal Customers'
            WHEN R_Score >= 4 AND F_Score >= 3 THEN 'Potential Loyalists'
            WHEN R_Score < 3 AND M_Score >= 3 THEN 'At Risk'
            WHEN R_Score < 2 THEN 'Lost'
            WHEN M_Score >= 4 THEN 'Big Spenders'
            WHEN F_Score >= 4 THEN 'Frequent Buyers'
            ELSE 'Potential'
        END as Customer_Segment
    FROM rfm_scores;
""")
conn.commit()
print("✅ Customer Segments table created")

# ===== DISPLAY RESULTS =====
print("\n" + "=" * 70)
print("CUSTOMER SEGMENT ANALYSIS")
print("=" * 70)

cursor.execute("""
    SELECT 
        Customer_Segment,
        COUNT(*) as Num_Customers,
        ROUND(AVG(Monetary), 2) as Avg_Spending,
        ROUND(AVG(Frequency), 2) as Avg_Orders,
        ROUND(SUM(Monetary), 2) as Segment_Revenue
    FROM rfm_segments
    GROUP BY Customer_Segment
    ORDER BY Segment_Revenue DESC
""")

print(f"\n{'Segment':<20} {'Customers':<12} {'Avg Spend':<14} {'Avg Orders':<12} {'Total Revenue':<16}")
print("-" * 74)

results = cursor.fetchall()
for row in results:
    segment, count, avg_spend, avg_orders, total_rev = row
    print(f"{segment:<20} {count:<12} ${avg_spend:<13.2f} {avg_orders:<12.1f} ${total_rev:<15.2f}")

# ===== TOP CHAMPIONS =====
print("\n" + "=" * 70)
print("🏆 TOP 10 CHAMPIONS (Best Customers)")
print("=" * 70)

cursor.execute("""
    SELECT 
        CustomerID,
        ROUND(Monetary, 2) as Total_Spent,
        Frequency as Purchases,
        Recency_Days as Days_Since_Purchase
    FROM rfm_segments
    WHERE Customer_Segment = 'Champions'
    ORDER BY Monetary DESC
    LIMIT 10
""")

champion_results = cursor.fetchall()
if champion_results:
    print(f"\n{'Customer ID':<15} {'Total Spent':<16} {'Purchases':<12} {'Days Since':<15}")
    print("-" * 58)
    for row in champion_results:
        cust_id, spent, freq, recency = row
        print(f"{cust_id:<15} ${spent:<15.2f} {freq:<12} {recency:<15}")
else:
    print("\n✓ No Champions found (all customers are potential)")

# ===== TOP LOYAL CUSTOMERS =====
print("\n" + "=" * 70)
print("👥 TOP 10 LOYAL CUSTOMERS")
print("=" * 70)

cursor.execute("""
    SELECT 
        CustomerID,
        ROUND(Monetary, 2) as Total_Spent,
        Frequency as Purchases
    FROM rfm_segments
    WHERE Customer_Segment = 'Loyal Customers'
    ORDER BY Monetary DESC
    LIMIT 10
""")

loyal_results = cursor.fetchall()
if loyal_results:
    print(f"\n{'Customer ID':<15} {'Total Spent':<16} {'Purchases':<12}")
    print("-" * 43)
    for row in loyal_results:
        cust_id, spent, freq = row
        print(f"{cust_id:<15} ${spent:<15.2f} {freq:<12}")
else:
    print("\n✓ No Loyal Customers found yet")

# ===== AT RISK =====
print("\n" + "=" * 70)
print("⚠️ AT RISK CUSTOMERS (Need Retention)")
print("=" * 70)

cursor.execute("""
    SELECT 
        COUNT(*) as Count,
        ROUND(COALESCE(SUM(Monetary), 0), 2) as Total_Value,
        ROUND(COALESCE(AVG(Monetary), 0), 2) as Avg_Value
    FROM rfm_segments
    WHERE Customer_Segment = 'At Risk'
""")

at_risk = cursor.fetchone()
if at_risk[0] > 0:
    print(f"\nNumber of At-Risk Customers: {at_risk[0]}")
    print(f"Total Value at Risk: ${at_risk[1]:.2f}")
    print(f"Average Customer Value: ${at_risk[2]:.2f}")
else:
    print("\n✓ No At-Risk customers currently")

# ===== BIG SPENDERS =====
print("\n" + "=" * 70)
print("💰 TOP 10 BIG SPENDERS")
print("=" * 70)

cursor.execute("""
    SELECT 
        CustomerID,
        ROUND(Monetary, 2) as Total_Spent,
        Frequency as Purchases
    FROM rfm_segments
    WHERE Customer_Segment = 'Big Spenders'
    ORDER BY Monetary DESC
    LIMIT 10
""")

big_spenders = cursor.fetchall()
if big_spenders:
    print(f"\n{'Customer ID':<15} {'Total Spent':<16} {'Purchases':<12}")
    print("-" * 43)
    for row in big_spenders:
        cust_id, spent, freq = row
        print(f"{cust_id:<15} ${spent:<15.2f} {freq:<12}")
else:
    print("\n✓ No Big Spenders identified")

# ===== RECENCY =====
print("\n" + "=" * 70)
print("📅 RECENCY ANALYSIS (When Did They Last Buy?)")
print("=" * 70)

cursor.execute("""
    SELECT 
        CASE 
            WHEN Recency_Days <= 30 THEN '0-30 Days (Very Recent)'
            WHEN Recency_Days <= 90 THEN '31-90 Days (Recent)'
            WHEN Recency_Days <= 180 THEN '91-180 Days (Moderate)'
            WHEN Recency_Days <= 360 THEN '181-360 Days (Old)'
            ELSE '360+ Days (Very Old)'
        END as Recency_Bracket,
        COUNT(*) as Num_Customers,
        ROUND(AVG(Monetary), 2) as Avg_Spending
    FROM rfm_segments
    GROUP BY 
        CASE 
            WHEN Recency_Days <= 30 THEN 1
            WHEN Recency_Days <= 90 THEN 2
            WHEN Recency_Days <= 180 THEN 3
            WHEN Recency_Days <= 360 THEN 4
            ELSE 5
        END
    ORDER BY 
        CASE 
            WHEN Recency_Days <= 30 THEN 1
            WHEN Recency_Days <= 90 THEN 2
            WHEN Recency_Days <= 180 THEN 3
            WHEN Recency_Days <= 360 THEN 4
            ELSE 5
        END
""")

print(f"\n{'Recency':<30} {'Customers':<12} {'Avg Spending':<16}")
print("-" * 58)

for row in cursor.fetchall():
    bracket, count, avg = row
    print(f"{bracket:<30} {count:<12} ${avg:<15.2f}")

# ===== FREQUENCY =====
print("\n" + "=" * 70)
print("🔄 FREQUENCY ANALYSIS (How Often Do They Buy?)")
print("=" * 70)

cursor.execute("""
    SELECT 
        CASE 
            WHEN Frequency >= 10 THEN '10+ purchases'
            WHEN Frequency >= 5 THEN '5-9 purchases'
            WHEN Frequency >= 3 THEN '3-4 purchases'
            WHEN Frequency >= 2 THEN '2 purchases'
            ELSE '1 purchase'
        END as Frequency_Bracket,
        COUNT(*) as Num_Customers,
        ROUND(AVG(Monetary), 2) as Avg_Spending,
        ROUND(SUM(Monetary), 2) as Total_Revenue
    FROM rfm_segments
    GROUP BY 
        CASE 
            WHEN Frequency >= 10 THEN 1
            WHEN Frequency >= 5 THEN 2
            WHEN Frequency >= 3 THEN 3
            WHEN Frequency >= 2 THEN 4
            ELSE 5
        END
    ORDER BY 
        CASE 
            WHEN Frequency >= 10 THEN 1
            WHEN Frequency >= 5 THEN 2
            WHEN Frequency >= 3 THEN 3
            WHEN Frequency >= 2 THEN 4
            ELSE 5
        END
""")

print(f"\n{'Frequency':<30} {'Customers':<12} {'Avg Spend':<16} {'Total Revenue':<16}")
print("-" * 74)

for row in cursor.fetchall():
    bracket, count, avg, total = row
    print(f"{bracket:<30} {count:<12} ${avg:<15.2f} ${total:<15.2f}")

# ===== MONETARY =====
print("\n" + "=" * 70)
print("💵 MONETARY ANALYSIS (How Much Do They Spend?)")
print("=" * 70)

cursor.execute("""
    SELECT 
        CASE 
            WHEN Monetary >= 5000 THEN '$5000+ (High Value)'
            WHEN Monetary >= 2000 THEN '$2000-$4999'
            WHEN Monetary >= 500 THEN '$500-$1999'
            WHEN Monetary >= 100 THEN '$100-$499'
            ELSE 'Under $100'
        END as Bracket,
        COUNT(*) as Num_Customers,
        ROUND(SUM(Monetary), 2) as Total_Revenue
    FROM rfm_segments
    GROUP BY 
        CASE 
            WHEN Monetary >= 5000 THEN 1
            WHEN Monetary >= 2000 THEN 2
            WHEN Monetary >= 500 THEN 3
            WHEN Monetary >= 100 THEN 4
            ELSE 5
        END
    ORDER BY 
        CASE 
            WHEN Monetary >= 5000 THEN 1
            WHEN Monetary >= 2000 THEN 2
            WHEN Monetary >= 500 THEN 3
            WHEN Monetary >= 100 THEN 4
            ELSE 5
        END
""")

print(f"\n{'Spending Tier':<30} {'Customers':<12} {'Total Revenue':<16}")
print("-" * 58)

for row in cursor.fetchall():
    bracket, count, revenue = row
    print(f"{bracket:<30} {count:<12} ${revenue:<15.2f}")

# ===== SUMMARY =====
print("\n" + "=" * 70)
print("✅ ANALYSIS COMPLETE!")
print("=" * 70)

cursor.execute("SELECT COUNT(*) FROM rfm_segments;")
total_customers = cursor.fetchone()[0]
print(f"\nTotal Customers Analyzed: {total_customers:,}")
print(f"Tables Created: rfm_metrics, rfm_scores, rfm_segments")
print(f"Status: ✅ Ready for insights and recommendations")

print("\n" + "=" * 70)

conn.close()