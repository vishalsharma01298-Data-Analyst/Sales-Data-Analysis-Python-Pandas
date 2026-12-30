# Sales Forecast — Next 3 Months

Monthly sales forecasting on 24 months of sales data (Jan 2024 – Dec 2025), comparing four simple methods with a backtest and forecasting **Jan–Mar 2026** with the most accurate one.

![Sales Forecast Dashboard Preview](dashboard-preview.svg)

> Note: The dataset in this project is synthetic, generated for portfolio demonstration.

## 📊 Data at a Glance

| Metric | Value |
|---|---|
| Period | Jan 2024 – Dec 2025 (24 months) |
| 2024 sales | ₹2,36,50,830 |
| 2025 sales | ₹2,73,75,770 |
| Year-on-year growth | **+15.7%** |
| Best month | Nov 2025 — ₹27,48,503 (festival season) |
| Weakest month | Feb 2024 — ₹16,57,409 |

## 🔍 Method Comparison (Backtest)

Each method was trained on the first 21 months and tested on the last 3 months (Oct–Dec 2025), so accuracy is measured on data the method had not seen.

| Method | MAE (₹) | MAPE | Verdict |
|---|---:|---:|---|
| Naive (repeat last month) | 3,00,277 | 11.15% | Weak |
| 3-month moving average | 3,17,055 | 11.77% | Weak — misses festival spike |
| Linear trend | 2,94,133 | 10.91% | Weak — ignores seasonality |
| **Seasonal naive × YoY growth** | **93,128** | **3.45%** | **Best** ✅ |

**Key insight:** Sales have a strong festival season (Oct–Nov). Methods that ignore seasonality miss the spike by ~11%, while using the same month last year, adjusted for growth, cuts the error to 3.45%.

## 🔮 Forecast — Jan to Mar 2026

| Month | Forecast sales (₹) |
|---|---:|
| Jan 2026 | 22,03,135 |
| Feb 2026 | 20,59,842 |
| Mar 2026 | 24,98,632 |

February is expected to dip (historically the weakest month) and March to recover strongly, in line with the seasonal pattern of the last two years.

## 🛠️ How It Works

1. Load 24 months of sales.
2. Backtest four methods on the last 3 months using MAE and MAPE.
3. Pick the method with the lowest MAPE — seasonal naive × year-on-year growth (average growth factor 1.157).
4. Forecast the next 3 months: same month last year × growth factor.

## 📁 Project Structure

```
├── data/
│   ├── monthly_sales.csv            # 24 months of sales and orders
│   └── forecast_next_3_months.csv   # Jan-Mar 2026 forecast
└── src/
    └── sales_forecast.py            # Python / Pandas implementation
```

## ▶️ Run It

```bash
pip install -r requirements.txt
python src/sales_forecast.py
```

## 🧰 Tools Used

Python · Pandas · Backtesting (MAE / MAPE) · Seasonality analysis
