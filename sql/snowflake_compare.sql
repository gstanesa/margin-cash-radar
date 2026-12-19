-- Read-only. Expect 20 rows, no differences and 19 non-null cycles.
with m as (
    select t.*, c.ccc as prior_cycle
    from MARGIN_CASH_RADAR.DBT_RADAR.QUARTERLY_METRICS t
    left join MARGIN_CASH_RADAR.DBT_RADAR.QUARTERLY_METRICS c
      on c.quarter_end=dateadd(year,-1,t.quarter_end)
)
select m.quarter_end, m.dso, m.dio, m.dpo, m.ccc, m.prior_cycle,
       m.average_wc, m.sales, m.cost_of_sales, m.quarter_days,
       (m.quarter_end is null or a.date is null
        or m.ending_wc is distinct from a.working_capital
        or m.average_wc is distinct from (a.avg_ar+a.avg_inventory-a.avg_ap)
        or m.sales is distinct from a.sales
        or m.cost_of_sales is distinct from a.cost_of_sales
        or m.gross_profit is distinct from a.gross_profit
        or m.quarter_days is distinct from a.quarter_days
        or round(m.gross_margin_pct,2) is distinct from round(a.gross_margin_pct,2)
        or round(m.dso,2) is distinct from round(a.dso,2)
        or round(m.dio,2) is distinct from round(a.dio,2)
        or round(m.dpo,2) is distinct from round(a.dpo,2)
        or round(m.ccc,2) is distinct from round(a.ccc,2)) as differs
from m full join MARGIN_CASH_RADAR.ANALYTICS.QUARTERLY_METRICS a
on m.quarter_end=a.date
order by m.quarter_end;
