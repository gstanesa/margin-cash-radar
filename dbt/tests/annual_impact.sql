-- Historical anchors remain fixed while eligible pairs grow with the sample.
with m as (select * from {{ ref('quarterly_metrics') }}),
benchmarks as (
{% for quarters in [1,4] %}
 select c.quarter_end, {{ quarters }} as periods,
        ((avg(p.dso)-c.dso)*c.sales +
        (avg(p.dio)-c.dio+c.dpo-avg(p.dpo))*c.cost_of_sales)
        / c.quarter_days / 1000000 as net_m
 from m c join m p on p.quarter_end between
    {{ dbt.dateadd('year', -1, 'c.quarter_end') }} and
    {% if quarters == 1 %}{{ dbt.dateadd('year', -1, 'c.quarter_end') }}
    {% else %}cast(date_trunc('quarter',c.quarter_end) as date)-1{% endif %}
 group by c.quarter_end,c.dso,c.dio,c.dpo,c.sales,c.cost_of_sales,c.quarter_days
 having count(p.ccc)={{ quarters }}
 {% if not loop.last %}union all{% endif %}
{% endfor %}
)
select periods from benchmarks
group by periods
having count(net_m)<>(select count(*)-5 from m)
 or count(case when quarter_end=date '2026-09-30'
 and abs(net_m-case periods when 1 then 243.41 else 153.49 end)<=0.01 then 1 end)<>1
union all
select 0 where (select count(distinct periods) from benchmarks)<>2
