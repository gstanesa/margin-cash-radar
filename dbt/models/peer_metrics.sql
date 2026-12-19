{{ config(enabled=target.type == 'duckdb' and var('peers', false)) }}

with source_rows as (
    select * from read_csv_auto('../peers/filings.csv')
), averages as (
    select c.*, c.quarter_end - c.opening_date as quarter_days,
           (p.receivables + c.receivables) / 2.0 as avg_ar,
           (p.inventory + c.inventory) / 2.0 as avg_inventory,
           (p.payables + c.payables) / 2.0 as avg_ap
    from source_rows c
    left join source_rows p
      on c.symbol = p.symbol and c.opening_date = p.quarter_end
    where c.opening_date is not null
), ratios as (
    select *, gross_profit * 100.0 / nullif(sales, 0) as gross_margin_pct,
           avg_ar * quarter_days / nullif(sales, 0) as dso,
           avg_inventory * quarter_days / nullif(cost_of_sales, 0) as dio,
           avg_ap * quarter_days / nullif(cost_of_sales, 0) as dpo,
           avg_ar + avg_inventory - avg_ap as average_wc
    from averages
)
select *, dso + dio - dpo as ccc from ratios
