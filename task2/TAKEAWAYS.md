# Task 2 Takeaways — Tips Dataset Charts

Dataset: `sns.load_dataset("tips")` (244 meals, no missing values). I also added a `tip_pct` column (`tip / total_bill * 100`) to see percentage tips alongside dollar tips.

## What each chart shows
1. **Total bills (histogram):** Most bills sit between **$10 and $25** (70.5% of them). Median is **$17.80**, mean is **$19.79**, and a few big tables push the max up to $50.81.
2. **Tips by day (box plot + bar chart):** **Sunday** had the highest average tip (**$3.26**, median **$3.15**), followed by **Saturday** (**$2.99**), **Thursday** (**$2.77**), and **Friday** (**$2.73**). Weekends are also more spread out.
3. **Bill vs. tip by meal time (scatter plot):** Bigger bills generally meant bigger tips at both lunch and dinner (`r = 0.676`). Most of the really large bills happened at dinner.
4. **Correlation heatmap:** Out of the original numeric columns, `total_bill` and `tip` move together the most (**r = 0.676**), then `total_bill` and party `size` (**r = 0.598**). Interestingly, `tip_pct` actually dips a bit as the bill gets bigger (**r = -0.339**).

All four main charts are combined into [tips_overview.png](tips_overview.png) at 150 dpi using a color-blind friendly palette.
