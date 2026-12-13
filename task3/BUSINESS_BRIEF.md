# One-Page Business Brief — 2025 Sales Trend Analysis

## Context
I looked at **2,000 simulated e-commerce orders** from **300 customers** across 2025. Total revenue came out to **$2,404,233.29**, with an average order value of **$1,202.12**.

*Note: This is generated practice data (`orders_simulated.csv`, created with `numpy.random.default_rng(42)`), not real customer orders. Zero missing values and zero duplicates.*

## Key findings
- **Best & worst months:** Revenue peaked in **February 2025 ($232,027.20, +20.0% MoM)** and hit its lowest point in **August 2025 ($179,783.75, -18.9% MoM)** — a **$52,243.45** swing.
- **Categories:**
  - **Fashion:** $853,984.93 (**35.5%** of revenue, 700 orders, avg $1,219.98)
  - **Electronics:** $722,645.53 (**30.1%** of revenue, 621 orders, avg $1,163.68)
  - **Home:** $464,114.66 (**19.3%** of revenue, 381 orders, avg $1,218.15)
  - **Books:** $363,488.17 (**15.1%** of revenue, 298 orders, avg $1,219.76)
- **Top customers:** The **top 10% (30 customers)** brought in **18.9% ($455,331.97)** of revenue, and the **top 20% (60 customers)** brought in **33.9% ($814,653.97)**. Since the synthetic data assigns customer IDs evenly, there isn't an extreme 80/20 skew here.

## Recommendations
1. **Reward the top 10%:** Test a simple loyalty perk for the top 30 customers ($455,331.97 in spend, 18.9% of total sales) to keep them ordering.
2. **Focus promo spend on Fashion & Electronics:** They already make up **65.6% ($1,576,630.46)** of revenue. Pair them with Home (19.3%) or Books (15.1%) bundles to bump up order size.
3. **Boost the August–October dip:** Those three months were the slowest ($179.8K–$183.4K vs. $232.0K in Feb). Running a targeted sale before August could help smooth out monthly revenue.

## Next steps
- Run the same analysis on real order history with signup dates and churn flags so we can check actual repeat rates and true 80/20 concentration.
- Add product margins so promos don't just chase revenue at the expense of profit.
