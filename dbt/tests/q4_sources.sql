-- The sample begins after Q3 2021. Its accession is pinned separately.
select q.quarter_end from {{ ref('stg_income') }} q
left join {{ ref('stg_income') }} p on p.quarter_end=cast(date_trunc('quarter',q.quarter_end) as date)-1
where q.is_derived is distinct from (month(q.quarter_end)=12)
   or (q.is_derived and (q.nine_month_accn is null or q.nine_month_accn is distinct from
       case when q.quarter_end=date '2021-12-31' then '0000815556-21-000040' else p.filing_id end))
   or (q.quarter_end=date '2021-12-31' and abs(q.sales-1531800000)>100000)
