with impacts as (
 select c.quarter_end,
        ((p.dso-c.dso)*c.sales + (p.dio-c.dio+c.dpo-p.dpo)*c.cost_of_sales)
          / c.quarter_days / 1000000 as net_m
 from {{ ref('quarterly_metrics') }} c
 join {{ ref('quarterly_metrics') }} p
   on p.quarter_end={{ dbt.dateadd('year', -1, 'c.quarter_end') }}
)
select count(net_m) as comparisons from impacts
having count(net_m)<>15 or
       count(case when quarter_end=date '2026-09-30' and abs(net_m-243.41)<=0.01 then 1 end)<>1
