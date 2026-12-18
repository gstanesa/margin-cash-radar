-- Run against the existing view. Excel C19:D22. Q4 2021 derived sales exceed the release by $100,000.
WITH impact AS (
    SELECT c.date,
           (p.dso - c.dso) * c.sales / c.quarter_days AS ar_impact,
           (p.dio - c.dio) * c.cost_of_sales / c.quarter_days AS inventory_impact,
           (c.dpo - p.dpo) * c.cost_of_sales / c.quarter_days AS ap_impact
    FROM MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS c
    LEFT JOIN MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS p
      ON p.date = DATEADD(year, -1, c.date)
),
raw_check AS (
    SELECT COUNT(*) AS raw_rows, COUNT(DISTINCT b.accn) AS filing_ids,
           COUNT(DISTINCT CASE WHEN b.date BETWEEN '2021-12-31' AND '2026-09-30'
               AND b.date = LAST_DAY(b.date, 'quarter')
               AND i.quarter_start = DATE_TRUNC('quarter', b.date)
               AND b.filed=i.filed AND b.unit='USD' AND i.unit='USD'
               AND b.receivables+b.inventory-b.payables=b.working_capital
               AND i.sales-i.cost_of_sales=i.gross_profit THEN b.date END) AS valid_quarters
    FROM MARGIN_CASH_RADAR.RAW.BALANCES b
    FULL JOIN MARGIN_CASH_RADAR.RAW.INCOME i ON b.date=i.date AND b.accn=i.accn
),
checks AS (
    SELECT COUNT(*) AS n, COUNT(DISTINCT date) AS quarters, COUNT(ccc) AS cycles,
           COUNT(CASE WHEN date = '2025-09-30' AND ROUND(dso,2)=57.61
             AND ROUND(dio,2)=135.90 AND ROUND(dpo,2)=26.17 AND ROUND(ccc,2)=167.34 THEN 1 END) AS excel25,
           COUNT(CASE WHEN date = '2026-09-30' AND ROUND(dso,2)=59.25
             AND ROUND(dio,2)=118.90 AND ROUND(dpo,2)=28.63 AND ROUND(ccc,2)=149.52 THEN 1 END) AS excel26
    FROM MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS
), annual AS (
    SELECT COUNT(DISTINCT CASE WHEN ar_impact + inventory_impact + ap_impact IS NOT NULL
                               THEN date END) AS yoy,
           ROUND(MAX(CASE WHEN date = '2026-09-30'
                     THEN ar_impact + inventory_impact + ap_impact END) / 1000000, 2) AS net_m
    FROM impact
)
SELECT CASE WHEN n=20 AND quarters=20 AND cycles=19 AND yoy=15
                 AND raw_rows=20 AND filing_ids=20 AND valid_quarters=20
                 AND excel25=1 AND excel26=1 AND net_m=243.41
            THEN 'PASS' ELSE 'CHECK' END AS result,
       n AS row_count, quarters, cycles, yoy, excel25, excel26, net_m, valid_quarters
FROM checks CROSS JOIN annual CROSS JOIN raw_check;
