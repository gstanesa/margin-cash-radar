-- A full join exposes orphans on either side. Exact quarter starts catch YTD flows.
select b.quarter_end, i.quarter_end as income_end
from {{ ref('stg_balances') }} b
full join {{ ref('stg_income') }} i
  on b.quarter_end=i.quarter_end and b.filing_id=i.filing_id
where b.filing_id is null or i.filing_id is null or trim(b.filing_id)=''
   or b.filed is null or i.filed is null or b.filed<>i.filed
   or coalesce(b.unit,'')<>'USD' or coalesce(i.unit,'')<>'USD'
   or i.quarter_start is null or i.quarter_start<>date_trunc('quarter', i.quarter_end)
