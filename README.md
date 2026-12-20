# Sri Lanka Tourist Arrivals Dashboard (2024â€“2025)

## Question
How did tourist arrivals to Sri Lanka change from 2024 to 2025, which countries do visitors come from, and when do they come?

## Dataset
Monthly tourist arrivals by country of residence for Januaryâ€“December 2024 and Januaryâ€“December 2025, published by the [Sri Lanka Tourism Development Authority (SLTDA)](https://www.sltda.gov.lk/). The two yearly Excel files were combined into one table of 4,656 rows (year, month, country, arrivals).

## Tools
Microsoft Excel (Excel Table, SUMIFS, growth and share formulas, charts), Power BI (interactive dashboard, DAX measures, what-if parameter), Python/Pandas (combining the two files)

## Project Files
| File | What it contains |
|---|---|
| `excel/sri_lanka_tourist_arrivals.xlsx` | Monthly comparison and top-15 markets, built with SUMIFS formulas, with charts |
| `dashboard/sri_lanka_tourism_dashboard.pbix` | Power BI dashboard with a what-if arrivals growth slider |
| `data/sri_lanka_tourist_arrivals_2024_2025.csv` | Cleaned, combined data (one row per country per month) |
| `make_charts.py` | Draws the README charts |

## Data Preparation
- Converted the two wide tables (one column per month) into one long table with Year, Month and Country columns, which is easier to filter and chart.
- Checked that every country's monthly numbers add up to its yearly total, and that the monthly totals match SLTDA's published totals (2,053,465 for 2024 and 2,362,521 for 2025).
- Standardised country names that were spelled differently in the two years (for example "Viet Nam" and "Vietnam", "Kosovar" and "Kosovo").

## Power BI Dashboard
![Power BI dashboard](images/powerbi_dashboard_v2.png)

- **KPI cards:** arrivals in 2024, arrivals in 2025 and growth %, built with DAX measures (`CALCULATE`, `DIVIDE`).
- **Charts:** monthly arrivals for both years, and the top 10 countries in 2025.
- **What-if slider:** choose a growth % and the Expected Arrivals card shows what next year would look like. For example, 10% growth on 2025 gives about 2.60 million tourists.

```
Expected Arrivals = [Arrivals 2025] * (1 + [growth % chosen on the slider] / 100)
```

The slider is a simple "what if" calculation, not a forecast. Two years of data is too short to train and test a forecasting model.

## Key Findings
1. **Sri Lanka welcomed 2,362,521 tourists in 2025, up 15.1% from 2,053,465 in 2024.**
2. **Every month of 2025 was higher than the same month in 2024.** The biggest increase was in September (+30.2%) and the smallest in December (+4.2%).
3. **Clear seasonality:** December and January are the peak months (over 250,000 arrivals each in 2025), while May and June are the quietest (about 133,000â€“138,000).
4. **India is by far the largest market**, with 531,511 visitors in 2025 (22.5% of all arrivals) and growth of 27.5%.
5. **The United Kingdom overtook Russia as the second-largest market.** UK arrivals grew 19.0%, while Russian arrivals fell 7.6%.
6. **The top 10 countries provide 68.5% of all tourists.**
7. **Fast-growing markets** (among countries with at least 10,000 visitors in 2024): Pakistan (+65.8%), Bangladesh (+50.6%) and Italy (+30.3%). Arrivals from the Maldives fell 21.3%.

![Monthly arrivals](images/monthly_arrivals.png)
![Top markets](images/top_markets.png)

## Recommendations
- Target promotions at Mayâ€“June, the low season, for example through offers for Indian and South Asian travellers who are close by.
- Keep investing in the fast-growing South Asian markets (India, Bangladesh, Pakistan).
- Look into the fall in Russian and Maldivian arrivals (for example flight routes or prices).
- Reduce dependence on a few markets by promoting Sri Lanka in growing European markets such as the Netherlands, France and Italy.

## Limitations
- Only two years of data, so the trend may change in later years.
- Country of residence is recorded, not nationality.
