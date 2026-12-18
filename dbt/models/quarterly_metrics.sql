with inputs as (
    select b.quarter_end, b.filing_id, b.filed, i.is_derived,
           i.sales, i.cost_of_sales, i.gross_profit,
           datediff('day', i.quarter_start, b.quarter_end) + 1 as quarter_days,
           b.receivables + b.inventory - b.payables as ending_wc,
           (b.receivables + p.receivables) / 2.0 as avg_ar,
           (b.inventory + p.inventory) / 2.0 as avg_inventory,
           (b.payables + p.payables) / 2.0 as avg_ap
    from {{ ref('stg_balances') }} b
    join {{ ref('stg_income') }} i using (quarter_end, filing_id)
    left join {{ ref('stg_balances') }} p
      on p.quarter_end = cast(date_trunc('quarter', b.quarter_end) as date) - 1
), days_metrics as (
    select *, avg_ar + avg_inventory - avg_ap as average_wc,
           gross_profit * 100.0 / nullif(sales, 0) as gross_margin_pct,
           avg_ar * quarter_days / nullif(sales, 0) as dso,
           avg_inventory * quarter_days / nullif(cost_of_sales, 0) as dio,
           avg_ap * quarter_days / nullif(cost_of_sales, 0) as dpo
    from inputs
)
select *, dso + dio - dpo as ccc from days_metrics
