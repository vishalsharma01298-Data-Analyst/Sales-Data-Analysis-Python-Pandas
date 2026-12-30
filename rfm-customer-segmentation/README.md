# E-commerce Customer Segmentation — RFM Analysis

Customer segmentation of an e-commerce order dataset using **RFM (Recency, Frequency, Monetary)** analysis in **Python (Pandas)** and **SQL**, to identify Champions, Loyal, At-Risk and Lost customers for targeted retention campaigns.

![RFM Dashboard Preview](dashboard-preview.svg)

> Note: The dataset in this project is synthetic, generated for portfolio demonstration.

## 📊 Dataset at a Glance

| Metric | Value |
|---|---|
| Orders | 653 |
| Customers | 120 |
| Total revenue | ₹23,96,401 |
| Average order value | ₹3,670 |
| Period | Jan 2025 – Dec 2025 |

## 🔍 Key Findings

- **Champions drive the business:** 25 customers (21% of the base) contribute **₹11,63,622 — about 49% of total revenue**. Protecting this segment matters more than acquiring new customers.
- **At-Risk revenue is recoverable:** 14 At-Risk customers still account for **₹2,08,376** in past revenue — a win-back campaign here has a clear, measurable target.
- **Electronics is the top category** with ₹9,93,478 (41% of revenue), followed by Sports (₹4,48,632) and Home (₹3,97,729).
- **East is the strongest region** (₹7,51,746), while North trails at ₹4,67,793 — a regional growth opportunity.
- **33 customers are Lost** but represent only ₹1,37,604 in revenue, so reactivation spend should stay low and targeted.

## 🧩 Segments

| Segment | Customers | Revenue (₹) | Suggested action |
|---|---:|---:|---|
| Champions | 25 | 11,63,622 | Loyalty rewards, early access, referrals |
| Loyal Customers | 7 | 3,67,693 | Upsell / cross-sell, membership offers |
| Needs Attention | 27 | 4,04,637 | Personalised offers to increase frequency |
| At Risk | 14 | 2,08,376 | Win-back campaign before they churn |
| New / Promising | 14 | 1,14,470 | Onboarding offers, second-purchase push |
| Lost | 33 | 1,37,604 | Low-cost reactivation only |

## 🛠️ How It Works

1. **Recency** — days since the customer's last order (as of 1 Jan 2026)
2. **Frequency** — total number of orders
3. **Monetary** — total amount spent
4. Each metric is scored 1–5 using quintiles, then customers are mapped to segments with business rules.

## 📁 Project Structure

```
├── data/
│   ├── ecommerce_orders.csv   # Order-level dataset
│   └── rfm_segments.csv       # Customer-level RFM scores and segments
├── sql/
│   └── rfm_queries.sql        # Same analysis in SQL (CTEs + NTILE window functions)
└── src/
    └── rfm_analysis.py        # Python / Pandas implementation
```

## ▶️ Run It

```bash
pip install -r requirements.txt
python src/rfm_analysis.py
```

This regenerates `data/rfm_segments.csv` and prints the segment summary.

## 🧰 Tools Used

Python · Pandas · SQL (CTEs, Window Functions) · Excel-ready CSV outputs
