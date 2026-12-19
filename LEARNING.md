# Gavin’s notes · December 18, 2026

I use dbt to turn raw data into tables or views and run checks on them. A model is the SQL that tells dbt what to build. A schedule can tell dbt when to run it.

A passing test means the data met the rule I checked. For example, checking that sales minus cost of sales equals gross profit still leaves me with a separate question. Did I use the right quarter?

I average the opening and closing balances because sales and costs cover the whole quarter. Using just the last day could give me a misleading picture of how much money Fastenal usually had tied up. Two snapshots are still an estimate.

## Forecast review · December 18

Staging is where I set up the raw numbers so they’re ready to use. The metrics model takes those numbers and calculates things like how many days inventory is tied up.

I want to keep the assumptions simple because too many guesses make the forecast harder to trust. The five inputs we use are sales growth, gross margin, collection days, inventory days and payables days.

I can’t use information that came out after the forecast date. I wouldn’t have known it then, and it could make my backtest look better than it really was. We also leave out same-day filings.

Getting inventory days wrong changes how much extra funding Fastenal needs. At our projected costs, each day is worth about $14 million, so being off by around ten days can change the whole answer.

I wouldn’t be very confident in a precise $147 million increase when we’ve missed by $127 million on average. I’d look at several scenarios, compare against holding investment flat and check the inventory assumption first.
