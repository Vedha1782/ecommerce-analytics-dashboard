-- Customer Segmentation using RFM
-- RFM = Recency, Frequency, Monetary

-- STEP 1: Calculate RFM metrics for each customer
CREATE TABLE rfm_metrics AS
SELECT
    CustomerID,
    MAX(InvoiceDate) as LastPurchaseDate,
    JULIANDAY (
        (
            SELECT MAX(InvoiceDate)
            FROM transactions_cleaned
        )
    ) - JULIANDAY (MAX(InvoiceDate)) as Recency_Days,
    COUNT(DISTINCT InvoiceNo) as Frequency,
    ROUND(SUM(Revenue), 2) as Monetary
FROM transactions_cleaned
GROUP BY
    CustomerID;

-- View RFM metrics
SELECT * FROM rfm_metrics LIMIT 20;

-- STEP 2: Create RFM Scores (1-5 scale)
CREATE TABLE rfm_scores AS
SELECT
    CustomerID,
    Recency_Days,
    Frequency,
    Monetary,
    -- Recency Score (5 = most recent)
    CASE
        WHEN Recency_Days <= 30 THEN 5
        WHEN Recency_Days <= 60 THEN 4
        WHEN Recency_Days <= 90 THEN 3
        WHEN Recency_Days <= 180 THEN 2
        ELSE 1
    END as R_Score,
    -- Frequency Score (5 = most frequent)
    CASE
        WHEN Frequency >= 20 THEN 5
        WHEN Frequency >= 10 THEN 4
        WHEN Frequency >= 5 THEN 3
        WHEN Frequency >= 2 THEN 2
        ELSE 1
    END as F_Score,
    -- Monetary Score (5 = highest spender)
    CASE
        WHEN Monetary >= 5000 THEN 5
        WHEN Monetary >= 2000 THEN 4
        WHEN Monetary >= 500 THEN 3
        WHEN Monetary >= 100 THEN 2
        ELSE 1
    END as M_Score
FROM rfm_metrics;

-- View RFM scores
SELECT * FROM rfm_scores LIMIT 20;

-- STEP 3: Segment customers based on RFM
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
        WHEN R_Score >= 4
        AND F_Score >= 4
        AND M_Score >= 4 THEN 'Champions'
        WHEN R_Score >= 3
        AND F_Score >= 3
        AND M_Score >= 3 THEN 'Loyal Customers'
        WHEN R_Score <= 2
        AND F_Score >= 3 THEN 'At Risk'
        WHEN R_Score < 2 THEN 'Lost'
        WHEN M_Score >= 4 THEN 'Big Spenders'
        WHEN F_Score >= 4 THEN 'Frequent Buyers'
        ELSE 'Potential'
    END as Customer_Segment
FROM rfm_scores;

-- View segments
SELECT * FROM rfm_segments LIMIT 20;

-- STEP 4: Segment Summary
SELECT
    Customer_Segment,
    COUNT(*) as Num_Customers,
    ROUND(AVG(Monetary), 2) as Avg_Spending,
    ROUND(AVG(Frequency), 2) as Avg_Orders,
    SUM(Monetary) as Segment_Revenue
FROM rfm_segments
GROUP BY
    Customer_Segment
ORDER BY Segment_Revenue DESC;

-- STEP 5: Top customers in each segment
SELECT
    'Champions - Top 5' as Segment,
    CustomerID,
    Monetary,
    Frequency
FROM rfm_segments
WHERE
    Customer_Segment = 'Champions'
ORDER BY Monetary DESC
LIMIT 5;

-- STEP 6: Recency Analysis
SELECT
    CASE
        WHEN Recency_Days <= 30 THEN '0-30 Days'
        WHEN Recency_Days <= 60 THEN '31-60 Days'
        WHEN Recency_Days <= 90 THEN '61-90 Days'
        WHEN Recency_Days <= 180 THEN '91-180 Days'
        ELSE '180+ Days'
    END as Recency_Bracket,
    COUNT(*) as Num_Customers,
    ROUND(AVG(Monetary), 2) as Avg_Spending
FROM rfm_segments
GROUP BY
    Recency_Bracket;

-- STEP 7: Frequency Analysis
SELECT
    CASE
        WHEN Frequency >= 20 THEN '20+ purchases'
        WHEN Frequency >= 10 THEN '10-19 purchases'
        WHEN Frequency >= 5 THEN '5-9 purchases'
        WHEN Frequency >= 2 THEN '2-4 purchases'
        ELSE '1 purchase'
    END as Frequency_Bracket,
    COUNT(*) as Num_Customers,
    ROUND(AVG(Monetary), 2) as Avg_Spending
FROM rfm_segments
GROUP BY
    Frequency_Bracket
ORDER BY Frequency DESC;

-- STEP 8: Monetary Analysis
SELECT
    CASE
        WHEN Monetary >= 5000 THEN '$5000+'
        WHEN Monetary >= 2000 THEN '$2000-$4999'
        WHEN Monetary >= 500 THEN '$500-$1999'
        WHEN Monetary >= 100 THEN '$100-$499'
        ELSE 'Under $100'
    END as Monetary_Bracket,
    COUNT(*) as Num_Customers,
    ROUND(AVG(Frequency), 2) as Avg_Frequency,
    SUM(Monetary) as Total_Revenue
FROM rfm_segments
GROUP BY
    Monetary_Bracket
ORDER BY Monetary DESC;