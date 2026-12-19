select cast(date as date) as quarter_end, cast(accn as varchar) as filing_id,
       cast(filed as date) as filed, unit,
       cast({% if target.type == 'duckdb' %}"start"{% else %}quarter_start{% endif %} as date) as quarter_start,
       cast(is_derived as boolean) as is_derived, nine_month_accn,
       cast(sales as decimal(20,0)) as sales,
       cast(cost_of_sales as decimal(20,0)) as cost_of_sales,
       cast(gross_profit as decimal(20,0)) as gross_profit
{% if target.type == 'duckdb' %}
from read_csv_auto('../data/income.csv')
{% else %}
from {{ source('raw', 'income') }}
{% endif %}
