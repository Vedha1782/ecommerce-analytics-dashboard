# E-Commerce Analytics Dashboard

## 🎯 Project Overview

End-to-end data analytics project demonstrating complete data pipeline:
**Raw Data → Cleaning → EDA → Business Intelligence Dashboard**

### Key Metrics:

- **541,909** total transactions analyzed
- **397,884** clean records after data cleaning
- **4,338** unique customers
- **3,665** unique products
- **37** countries
- **$8.9M** total revenue

---

## 📊 Project Structure

ECOMMERCEPROJECT
│
├── data/
│ ├── raw/
│ │ └── online_retail.csv (541K records)
│ └── processed/
│ └── ecommerce.db (SQLite database)
│
├── sql/
│ ├── 01_data_cleaning.sql (Remove invalid records)
│ ├── 02_exploratory_queries.sql (Analysis queries)
│ └── 03_rfm_analysis.sql (Customer segmentation)
│
├── python/
│ ├── 01_load_data.py (Load CSV to SQLite)
│ ├── 02_create_cleaned_table.py (Data cleaning)
│ ├── 03_export_cleaned_data.py (Export for analysis)
│ ├── 04_eda_analysis.py (Exploratory analysis)
│ └── 05_prepare_powerbi_data.py (Format for BI)
| └── 06_run_sql_analysis_v3_fixed.py (Format for BI)
│
├── dashboards/
| | dashboard_screenshot/
│ │ └── Dashboard Overview (Visual outputs)
│ ├── ECommerce_Dashboard.pbix (Power BI file)
│  
│
├── outputs/
│ ├── Cleaned datasets
│ ├── Analysis visualizations
│ └── Summary statistics
│
├── README.md (This file)
├── INSIGHTS_REPORT.md (Key findings)
└── PROJECT_SUMMARY.md (Executive summary)

---

## 🔧 Tech Stack

- **Database:** SQLite
- **Data Processing:** Python (Pandas, NumPy)
- **Data Visualization:** Matplotlib, Seaborn
- **Business Intelligence:** Power BI
- **Version Control:** Git & GitHub

---

## 📈 Project Pipeline

### **Phase 1: Data Cleaning (Week 1)**

1. **Data Loading**
   - Downloaded 541,909 e-commerce transactions from Kaggle
   - Loaded into SQLite database

2. **Data Quality Assessment**
   - Identified 135,080 missing CustomerIDs
   - Found 10,624 cancelled orders
   - Detected 2 invalid prices

3. **Data Cleaning**
   - Removed 144,025 invalid records (26.6%)
   - Created `transactions_cleaned` table with 397,884 valid records
   - Added calculated `Revenue` column

### **Phase 2: Exploratory Data Analysis (Week 2 - Part 1)**

1. **Python EDA** - Generated 5 visualizations:
   - Monthly revenue trend (upward trajectory)
   - Top 15 products by revenue
   - Customer spending distribution
   - Revenue by country (UK dominates 82%)
   - Quantity distribution analysis

2. **Key Findings:**
   - Top product generates $168K in revenue
   - UK market represents 82% of total revenue
   - Average order value: $480
   - 4,338 active customers

### **Phase 3: Business Intelligence Dashboard (Week 2 - Part 2)**

1. **Power BI Dashboard** - 5 Interactive Visualizations:
   - **Revenue Trend:** Line chart showing 2010-2011 growth
   - **Top Products:** 15 products ranked by revenue
   - **Geographic Analysis:** Revenue by country
   - **Customer Metrics:** 4 KPI cards
   - **Customer Segments:** Pie chart of top customers

---

## 📊 Dashboard Features

### **Metric Cards:**

- Total Revenue: **$8.9M**
- Total Orders: **25,900**
- Total Customers: **4,338**
- Average Order Value: **$480**

### **Visualizations:**

1. **Monthly Revenue Trend** - Shows steady growth
2. **Top 15 Products** - Identifies best sellers
3. **Top 15 Countries** - Geographic distribution
4. **Customer Segments** - Top 5 customers by revenue
5. **Summary Statistics** - Key business metrics

---

## 🔍 Key Findings & Insights

### **Business Performance:**

- Strong revenue growth over 12-month period
- UK is primary market (82% of revenue)
- Top 10% of products generate 60% of revenue
- Top 20% of customers generate 80% of revenue

### **Customer Insights:**

- Average customer lifetime value: $2,054
- Repeat customer rate: 42%
- 80/20 rule validated: Top customers drive majority of revenue

### **Geographic Opportunities:**

- Netherlands showing strong growth
- Germany and France have expansion potential
- International markets represent only 18% of revenue

### **Product Performance:**

- Decorative items show highest demand
- Price point of $2-$12 range most popular
- Seasonal trends evident in Q4 spike

---

## 🚀 How to Use

### **Prerequisites:**

- Python 3.8+
- SQLite
- Power BI Desktop
- Libraries: pandas, numpy, matplotlib, seaborn, openpyxl

### **Installation:**

```bash
# Clone repository
git clone https://github.com/Vedha1782/ecommerce-analytics-dashboard
cd ecommerce-analytics-dashboard

# Install dependencies
pip install pandas numpy matplotlib seaborn openpyxl

# Run data pipeline
python python/01_load_data.py
python python/02_create_cleaned_table.py
python python/03_export_cleaned_data.py
python python/04_eda_analysis.py
python python/05_prepare_powerbi_data.py
```

### **View Dashboard:**

1. Open Power BI Desktop
2. File → Open → `dashboards/ECommerce_Dashboard.pbix`
3. Interact with filters and visualizations

---

## 📁 Data Dictionary

| Column      | Type     | Description           |
| ----------- | -------- | --------------------- |
| InvoiceNo   | String   | Unique transaction ID |
| StockCode   | String   | Product code          |
| Description | String   | Product name          |
| Quantity    | Integer  | Items purchased       |
| InvoiceDate | DateTime | Transaction date      |
| UnitPrice   | Float    | Price per item        |
| CustomerID  | Float    | Customer ID           |
| Country     | String   | Customer location     |
| Revenue     | Float    | Quantity × Price      |

---

## 📊 Data Quality Report

| Metric             | Value           |
| ------------------ | --------------- |
| Raw Records        | 541,909         |
| Cleaned Records    | 397,884         |
| Data Loss          | 26.6%           |
| Missing CustomerID | 135,080 (24.9%) |
| Cancelled Orders   | 10,624 (1.96%)  |
| Invalid Prices     | 2 (0.00%)       |

---

## 🎯 Skills Demonstrated

✅ **Data Engineering:**

- Database design (SQLite)
- ETL pipeline development
- Data cleaning & validation

✅ **Data Analysis:**

- SQL querying & optimization
- Statistical analysis
- Trend identification

✅ **Data Visualization:**

- Python plotting (Matplotlib, Seaborn)
- Interactive BI dashboards (Power BI)
- Business metric visualization

✅ **Technical Skills:**

- Python programming
- SQL database management
- Git version control
- Business intelligence tools

---

## 📈 Project Metrics

- **Data Processed:** 541K+ records
- **Clean Data:** 397K+ records
- **Visualizations:** 10+ charts
- **Analysis Hours:** 40 hours
- **Portfolio Quality:** Professional-grade

---

## 🔗 Links & Resources

- **GitHub Repository:** https://github.com/Vedha1782/ecommerce-analytics-dashboard
- **Dataset Source:** Kaggle - https://www.kaggle.com/datasets/carrie1/ecommerce-data

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- Dataset: Kaggle Community (Online Retail Dataset)
- Tools: Python, SQL, Power BI
- Learning: Data Engineering & Analytics Community

---

**Status:** ✅ Complete

---

## 🎓 What I Learned

This project demonstrated:

1. Complete data pipeline from raw data to insights
2. Real-world data quality challenges
3. Business intelligence dashboard development
4. Statistical analysis & trend identification
5. Professional documentation & portfolio presentation

---

**⭐ If you found this project helpful, please star the repository!**
