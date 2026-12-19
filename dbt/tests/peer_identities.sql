{{ config(enabled=target.type == 'duckdb' and var('peers', false)) }}
with m as (select * from {{ ref('peer_metrics') }})
select symbol from m group by symbol
having count(*) <> 20 or count(distinct quarter_end) <> 20
union all
select symbol from m
where sales is null or cost_of_sales is null or sales <= 0 or cost_of_sales <= 0
   or gross_profit is distinct from sales-cost_of_sales
   or ccc is null or average_wc is null or gross_margin_pct is null
   or abs(ccc-(dso+dio-dpo))>0.000001
   or abs(average_wc-(sales*dso+cost_of_sales*(dio-dpo))/quarter_days)>0.01
   or abs(gross_margin_pct-100.0*gross_profit/sales)>0.000001
