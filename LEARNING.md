# Gavin’s notes · December 18, 2026

I use dbt to turn raw data into tables or views and run checks on them. A model is the SQL that tells dbt what to build. A schedule can tell dbt when to run it.

A passing test means the data met the rule I checked. For example, checking that sales minus cost of sales equals gross profit still leaves me with a separate question. Did I use the right quarter?

I average the opening and closing balances because sales and costs cover the whole quarter. Using just the last day could give me a misleading picture of how much money Fastenal usually had tied up. Two snapshots are still an estimate.
