select cast(date as date) as quarter_end, cast(accn as varchar) as filing_id,
       cast(filed as date) as filed, unit,
       cast(receivables as decimal(20,0)) as receivables,
       cast(inventory as decimal(20,0)) as inventory,
       cast(payables as decimal(20,0)) as payables,
       cast(working_capital as decimal(20,0)) as reported_wc
{% if target.type == 'duckdb' %}
from read_csv_auto('../data/quarterly.csv')
{% else %}
from {{ source('raw', 'balances') }}
{% endif %}
