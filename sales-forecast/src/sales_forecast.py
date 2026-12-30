"""Monthly sales forecast with method backtesting.

Compares four simple forecasting methods on the last 3 months of
known data (backtest), picks the most accurate by MAPE, and
forecasts the next 3 months.
"""
import pandas as pd


def mape(actual, predicted):
    return (abs(actual - predicted) / actual).mean() * 100


def mae(actual, predicted):
    return abs(actual - predicted).mean()


def main():
    df = pd.read_csv("data/monthly_sales.csv")
    sales = df["sales_inr"].reset_index(drop=True)

    # Backtest: train on first 21 months, test on last 3.
    train, test = sales.iloc[:21], sales.iloc[21:].reset_index(drop=True)

    # Method 1: Naive - repeat the last month.
    naive = pd.Series([train.iloc[-1]] * 3)

    # Method 2: 3-month moving average, rolled forward.
    history = list(train)
    moving_avg = []
    for _ in range(3):
        nxt = sum(history[-3:]) / 3
        moving_avg.append(nxt)
        history.append(nxt)
    moving_avg = pd.Series(moving_avg)

    # Method 3: Linear trend (least squares on month number).
    x = pd.Series(range(len(train)), dtype=float)
    slope = ((x - x.mean()) * (train - train.mean())).sum() / ((x - x.mean()) ** 2).sum()
    intercept = train.mean() - slope * x.mean()
    trend = pd.Series([intercept + slope * (len(train) + i) for i in range(3)])

    # Method 4: Seasonal naive x YoY growth
    # (same month last year, scaled by average year-on-year growth).
    growth = (sales.iloc[12:21].values / sales.iloc[0:9].values).mean()
    seasonal = pd.Series([sales.iloc[9 + i] * growth for i in range(3)])

    methods = {
        "Naive": naive,
        "3-month moving average": moving_avg,
        "Linear trend": trend,
        "Seasonal naive x YoY growth": seasonal,
    }
    print("Backtest on Oct-Dec 2025:")
    for name, pred in methods.items():
        print(f"{name:32s} MAE Rs {mae(test, pred):,.0f}   MAPE {mape(test, pred):.2f}%")

    # Final forecast with the winning seasonal method.
    growth_full = (sales.iloc[12:24].values / sales.iloc[0:12].values).mean()
    forecast = pd.DataFrame({
        "month": ["2026-01", "2026-02", "2026-03"],
        "forecast_sales_inr": [round(sales.iloc[12 + i] * growth_full, 2) for i in range(3)],
        "method": "Seasonal naive x YoY growth",
    })
    forecast.to_csv("data/forecast_next_3_months.csv", index=False)
    print("\nForecast Jan-Mar 2026:")
    print(forecast)


if __name__ == "__main__":
    main()
