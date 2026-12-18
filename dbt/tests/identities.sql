select m.quarter_end
from {{ ref('quarterly_metrics') }} m
join {{ ref('stg_balances') }} b using (quarter_end, filing_id)
where m.sales is null or m.sales<=0 or m.cost_of_sales is null or m.cost_of_sales<=0
   or m.gross_profit is null or m.sales-m.cost_of_sales<>m.gross_profit
   or m.ending_wc is null or b.reported_wc is null or m.ending_wc<>b.reported_wc
   or m.gross_margin_pct is null or abs(m.gross_margin_pct-100.0*m.gross_profit/m.sales)>0.00001
   or (m.quarter_end>date '2021-12-31' and
       (m.ccc is null or m.dso is null or m.dio is null or m.dpo is null
        or abs(m.ccc-(m.dso+m.dio-m.dpo))>0.00001))
