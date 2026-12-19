{{ config(enabled=target.type == 'duckdb' and var('peers', false)) }}
with fast as (select * from {{ ref('peer_metrics') }} where symbol='FAST')
select coalesce(m.quarter_end, f.quarter_end)
from {{ ref('quarterly_metrics') }} m full join fast f using (quarter_end, filing_id)
where m.quarter_end is null or f.quarter_end is null
   or m.sales is distinct from f.sales or m.cost_of_sales is distinct from f.cost_of_sales
   or m.ending_wc is distinct from f.receivables+f.inventory-f.payables
   or m.quarter_days is distinct from f.quarter_days
   or abs(m.gross_margin_pct-f.gross_margin_pct)>0.000001
   or (m.quarter_end > date '2021-12-31' and
      (m.average_wc is distinct from f.average_wc or abs(m.dso-f.dso)>0.000001
       or abs(m.dio-f.dio)>0.000001 or abs(m.dpo-f.dpo)>0.000001
       or abs(m.ccc-f.ccc)>0.000001))
