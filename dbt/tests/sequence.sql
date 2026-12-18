-- Keep the original sample and allow consecutive new quarters.
with q as (
 select *, lag(quarter_end) over(order by quarter_end) as prev_end
 from {{ ref('quarterly_metrics') }}
)
select count(*) as n from q
having count(*)<20 or count(distinct quarter_end)<>count(*)
    or min(quarter_end)<>date '2021-12-31' or max(quarter_end)<date '2026-09-30'
    or count(ccc)<>count(*)-1 or count(average_wc)<>count(*)-1
    or sum(case when quarter_end<>cast({{ dbt.dateadd("quarter", 1, "date_trunc('quarter', quarter_end)") }} as date)-1 or quarter_days is null or quarter_days not between 90 and 92
        or (prev_end is not null and prev_end<>cast(date_trunc('quarter',quarter_end) as date)-1)
        then 1 else 0 end)>0
