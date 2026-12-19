{{ config(enabled=target.type == 'duckdb' and var('peers', false)) }}
with f as (
    select *, lag(quarter_end) over w as prev_end, lag(filing_id) over w as prev_id,
           lag(fy_start) over w as prev_year
    from read_csv_auto('../peers/filings.csv')
    window w as (partition by symbol order by quarter_end)
), expected(symbol) as (values ('FAST'), ('GWW'), ('MSM'))
select symbol from expected full join f using(symbol)
group by symbol
having count(distinct quarter_end) <> 21 or count(distinct filing_id) <> 21
    or count(opening_date) <> 20 or count(*) <> 21
    or symbol not in ('FAST','GWW','MSM')
union all
select symbol from f
where opening_date is distinct from prev_end or filed is null or filed <= quarter_end
   or filed > date '2026-12-19' or form not in ('10-Q','10-K')
   or (form = '10-K' and prev_end is not null and
       (nine_month_id is distinct from prev_id or fy_start is distinct from prev_year))
   or (form = '10-Q' and nine_month_id is not null)
   or (symbol <> 'MSM' and (quarter_end <> last_day(quarter_end)
       or month(quarter_end)%3 <> 0 or quarter_end-opening_date not between 90 and 92))
   or (symbol = 'MSM' and quarter_end-opening_date <>
       case when quarter_end=date '2022-09-03' then 98 else 91 end)
