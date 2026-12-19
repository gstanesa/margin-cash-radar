-- Load data/quarterly.csv as RAW.BALANCES and data/income.csv as RAW.INCOME.
-- Rename start to quarter_start during import. Amounts are whole USD.
CREATE OR REPLACE VIEW MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS AS
WITH averages AS (
    SELECT b.date, i.sales, i.cost_of_sales, i.gross_profit, b.working_capital,
           DATEDIFF('day', i.quarter_start, b.date) + 1 AS quarter_days,
           (b.receivables + LAG(b.receivables) OVER (ORDER BY b.date)) / 2 AS avg_ar,
           (b.inventory + LAG(b.inventory) OVER (ORDER BY b.date)) / 2 AS avg_inventory,
           (b.payables + LAG(b.payables) OVER (ORDER BY b.date)) / 2 AS avg_ap
    FROM MARGIN_CASH_RADAR.RAW.BALANCES b
    JOIN MARGIN_CASH_RADAR.RAW.INCOME i ON b.date = i.date AND b.accn = i.accn
), ratios AS (
    SELECT *,
           avg_ar * quarter_days / NULLIF(sales, 0) AS dso,
           avg_inventory * quarter_days / NULLIF(cost_of_sales, 0) AS dio,
           avg_ap * quarter_days / NULLIF(cost_of_sales, 0) AS dpo,
           gross_profit * 100 / NULLIF(sales, 0) AS gross_margin_pct
    FROM averages
)
SELECT *, dso + dio - dpo AS ccc FROM ratios;

-- Expect 20 rows, 20 distinct quarters and 19 complete cycles.
SELECT COUNT(*) AS rows_loaded, COUNT(DISTINCT date) AS quarters, COUNT(ccc) AS cycles
FROM MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS;

-- Compare the same quarter a year ago at current daily sales and cost.
-- Positive amounts mean less average funding required. Round only at display.
WITH impact AS (
    SELECT c.date,
           (p.dso - c.dso) * c.sales / c.quarter_days AS ar_impact,
           (p.dio - c.dio) * c.cost_of_sales / c.quarter_days AS inventory_impact,
           (c.dpo - p.dpo) * c.cost_of_sales / c.quarter_days AS ap_impact
    FROM MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS c
    LEFT JOIN MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS p
      ON p.date = DATEADD(year, -1, c.date)
)
SELECT date, ROUND(ar_impact / 1000000, 2) AS ar_m,
       ROUND(inventory_impact / 1000000, 2) AS inventory_m,
       ROUND(ap_impact / 1000000, 2) AS ap_m,
       ROUND((ar_impact + inventory_impact + ap_impact) / 1000000, 2) AS net_impact_m
FROM impact ORDER BY date DESC;
