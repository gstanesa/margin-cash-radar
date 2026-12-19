-- SQLite only. Used by ratios.py for offline comparison. See dbt/models for the maintained metrics layer.
-- 1. Pair each balance sheet with the same quarter's income statement.
WITH joined AS (
    SELECT b.date, b.receivables, b.inventory, b.payables,
           i.sales, i.cost_of_sales, i.gross_profit,
           julianday(b.date) - julianday(i.start) + 1 AS days
    FROM balances AS b
    JOIN income AS i ON b.date = i.date AND b.accn = i.accn
),
-- 2. Last quarter's closing balance is this quarter's opening balance.
averages AS (
    SELECT *,
           (LAG(receivables) OVER (ORDER BY date) + receivables) / 2.0 AS avg_ar,
           (LAG(inventory) OVER (ORDER BY date) + inventory) / 2.0 AS avg_inventory,
           (LAG(payables) OVER (ORDER BY date) + payables) / 2.0 AS avg_ap
    FROM joined
),
-- 3. Convert each average balance to days of sales or costs.
ratios AS (
    SELECT date, 100.0 * gross_profit / sales AS margin_pct,
           avg_ar / sales * days AS dso,
           avg_inventory / cost_of_sales * days AS dio,
           avg_ap / cost_of_sales * days AS dpo
    FROM averages
)
-- 4. Subtract supplier financing. Round only the displayed answers.
SELECT date, ROUND(margin_pct, 2) AS margin_pct,
       ROUND(dso, 2) AS dso, ROUND(dio, 2) AS dio, ROUND(dpo, 2) AS dpo,
       ROUND(dso + dio - dpo, 2) AS ccc
FROM ratios
ORDER BY date;
