-- RFM Customer Segmentation (SQL version)
-- Table: ecommerce_orders(customer_id, order_date, region, category, amount_inr)

-- 1. Customer-level Recency, Frequency, Monetary
WITH rfm_base AS (
    SELECT
        customer_id,
        MAX(region) AS region,
        DATEDIFF(DAY, MAX(order_date), '2026-01-01') AS recency_days,
        COUNT(*) AS frequency,
        SUM(amount_inr) AS monetary_inr
    FROM ecommerce_orders
    GROUP BY customer_id
),

-- 2. Quintile scores (1-5) using NTILE window functions
rfm_scored AS (
    SELECT
        *,
        6 - NTILE(5) OVER (ORDER BY recency_days) AS r_score,
        NTILE(5) OVER (ORDER BY frequency) AS f_score,
        NTILE(5) OVER (ORDER BY monetary_inr) AS m_score
    FROM rfm_base
),

-- 3. Business segments
rfm_segments AS (
    SELECT
        *,
        CASE
            WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champions'
            WHEN f_score >= 4 AND m_score >= 3 THEN 'Loyal Customers'
            WHEN r_score >= 4 AND f_score <= 2 THEN 'New / Promising'
            WHEN r_score <= 2 AND (f_score >= 3 OR m_score >= 3) THEN 'At Risk'
            WHEN r_score <= 2 AND f_score <= 2 THEN 'Lost'
            ELSE 'Needs Attention'
        END AS segment
    FROM rfm_scored
)

-- 4. Segment summary for retention planning
SELECT
    segment,
    COUNT(*) AS customers,
    SUM(monetary_inr) AS revenue_inr,
    AVG(monetary_inr) AS avg_customer_value
FROM rfm_segments
GROUP BY segment
ORDER BY revenue_inr DESC;

-- 5. Top 10 customers by revenue
SELECT TOP 10 customer_id, region, recency_days, frequency, monetary_inr, segment
FROM rfm_segments
ORDER BY monetary_inr DESC;

-- 6. Revenue by category and region
SELECT category, COUNT(*) AS orders, SUM(amount_inr) AS revenue_inr
FROM ecommerce_orders
GROUP BY category
ORDER BY revenue_inr DESC;

SELECT region, COUNT(DISTINCT customer_id) AS customers, SUM(amount_inr) AS revenue_inr
FROM ecommerce_orders
GROUP BY region
ORDER BY revenue_inr DESC;
