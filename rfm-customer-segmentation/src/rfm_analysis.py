"""RFM customer segmentation for e-commerce orders.

Reads data/ecommerce_orders.csv, scores every customer on Recency,
Frequency and Monetary value (quintiles, 1-5), assigns a business
segment, and writes data/rfm_segments.csv.
"""
import pandas as pd

AS_OF = pd.Timestamp("2026-01-01")


def segment(row):
    r, f, m = row["r_score"], row["f_score"], row["m_score"]
    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    if f >= 4 and m >= 3:
        return "Loyal Customers"
    if r >= 4 and f <= 2:
        return "New / Promising"
    if r <= 2 and (f >= 3 or m >= 3):
        return "At Risk"
    if r <= 2 and f <= 2:
        return "Lost"
    return "Needs Attention"


def main():
    orders = pd.read_csv("data/ecommerce_orders.csv", parse_dates=["order_date"])

    rfm = (
        orders.groupby("customer_id")
        .agg(
            region=("region", "first"),
            last_order=("order_date", "max"),
            frequency=("order_date", "count"),
            monetary_inr=("amount_inr", "sum"),
        )
        .reset_index()
    )
    rfm["recency_days"] = (AS_OF - rfm["last_order"]).dt.days

    # Quintile scores: recent, frequent and high-spending customers score 5.
    rfm["r_score"] = pd.qcut(rfm["recency_days"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
    rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["m_score"] = pd.qcut(rfm["monetary_inr"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["segment"] = rfm.apply(segment, axis=1)

    out = rfm[["customer_id", "region", "recency_days", "frequency",
               "monetary_inr", "r_score", "f_score", "m_score", "segment"]]
    out = out.sort_values("monetary_inr", ascending=False)
    out.to_csv("data/rfm_segments.csv", index=False)

    print(out.groupby("segment").agg(
        customers=("customer_id", "count"),
        revenue_inr=("monetary_inr", "sum"),
    ).sort_values("revenue_inr", ascending=False))


if __name__ == "__main__":
    main()
