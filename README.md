# Margin & Cash Radar  |  Fastenal

**How much funding could Q4 growth require if inventory days rebound?** At 13.53% growth, repeating Q4 2025 inventory days implies **$146.84M more** average investment. Applying last year’s seasonal rise to the latest inventory days implies **$89.82M less**. Check inventory coverage and service levels before committing funds.

[Tableau dashboard](tableau/Fastenal%20Dashboard.twbx) · [Reviewer checks](tableau/README.md) · [Executive memo](MEMO.md) · [Download the interactive page](outputs/scenario.html) · [Hex import notebook](outputs/Fastenal.ipynb) · [Forecast method](FORECAST.md)

![Fastenal Q4 funding scenarios and historical forecast error](outputs/scenario.png)

Download the HTML file and open it locally. Five sliders run in the browser without a database, login or AI call. Try 124.46 inventory days. Reload to reset. The notebook is prepared for import, pending Hex access and live verification.

## What to watch

- **Q3 actuals.** Average investment rose $191.15M. At Q3 2026 volume, prior-year ratios imply $243.41M less funding required relative to that benchmark. Using the preceding four quarters’ mean gives $153.49M. These are selected comparisons, not bounds or cash savings.
- **Growth scenarios.** Downside, base and upside growth of 8.53%, 13.53% and 18.53% imply $11.80M, $146.84M and $281.89M more investment at 141.45 inventory days. These illustrative cases vary growth alone.
- **Next filing.** Compare actual inventory days with 130.91, the base break-even level. Recalculate with actual daily costs and customer and supplier timing. Service risk is unknown.
- **Reliability.** Next-quarter mean absolute errors were 10.60 inventory days, 0.91 collection days, 1.08 payable days, 3.16 growth points and 0.46 margin points. Price, mix and timing may explain changes.

## Does the model beat carrying the last average forward?

Mean absolute errors in USD millions. Scaled carry multiplies the prior average by forecast sales divided by the latest quarter’s sales. MAPE averages absolute errors as a percentage of actual average investment.

| Horizon | Cases | Model | Flat carry | Scaled carry | Model MAPE |
|---|---:|---:|---:|---:|---:|
| 1 quarter | 12 | 127.36 | 55.05 | 106.31 | 4.96% |
| 2 quarters | 11 | 121.82 | 94.84 | 130.14 | 4.72% |
| 3 quarters | 10 | 114.98 | 130.28 | 144.84 | 4.41% |
| 4 quarters | 9 | 108.83 | 172.63 | 111.88 | 4.12% |

Flat carry wins at one and two quarters. Overlapping forecasts are dependent and samples differ by horizon. Lower errors at longer horizons do not establish better performance. Filing cutoffs exclude same-day reports. No independent revision archive was available.

To regenerate the portfolio files, run `sh run_local.sh`, install `altair==5.5.0` and `vl-convert-python==1.9.0` in the project environment and run `.venv/bin/python scenario_page.py`. The page is a fixed Q4 2026 snapshot.

## Q3 2026 finding

Fastenal's cash conversion cycle fell from 167.34 to 149.52 days year over year. Inventory days fell by 17.00, more than offsetting the rise in collection days.

At Q3 2026 sales and cost levels, how much less average trade working capital did Fastenal need compared with keeping Q3 2025 days unchanged?

| Driver | Estimated funding avoided, USD millions |
| --- | ---: |
| Receivables | −43.92 |
| Inventory | +250.93 |
| Payables | +36.40 |
| **Net** | **+243.41** |

Multiply the change in collection days by daily sales and the changes in inventory and supplier days by daily cost of sales. More supplier days reduce funding needs. Cost of sales approximates purchases. Calculate with unrounded ratios. This comparison estimates average investment relative to a hypothetical baseline. Actual quarter-end trade working capital rose from $2,725.3M to $2,946.0M as the business grew. The estimate does not measure cash inflow.

[Practice workbook](outputs/lesson-05/Fastenal.xlsx) · [Completed Excel calculations](outputs/lesson-05/Fastenal-Completed.xlsx) · [Snowflake view and analysis](snowflake_metrics.sql)

Use the existing MARGIN_CASH_RADAR database with RAW and ANALYTICS schemas. Follow the import notes in the SQL file, then run its statements in order. The first quarter lacks an opening balance, so 20 quarters yield 19 complete cycles and 15 annual comparisons.

## Verification · December 18, 2026

The live Snowflake view returned 20 unique quarters, 19 cycles and 15 complete year-over-year comparisons. The first five annual results are empty because the first quarter lacks an opening balance and four earlier quarters are needed for comparison. All eight day measures matched Excel C19:D22 at two decimals. [Replay check](snowflake_replay.sql) · [Gavin’s notes](LEARNING.md)

The **$243.41M** difference depends on the comparison period. Using the simple mean of each day ratio from Q3 2025 through Q2 2026 instead gives **$153.49M** at the same Q3 2026 sales and costs. Actual average trade working capital rose from $2,728.25M to $2,919.40M. Inventory explains more than the entire net difference because receivables offset part of it. Supplier timing, price and product mix may affect the ratios. The analysis cannot establish faster physical turnover or cash savings.

## Run the three dbt models locally

From the repository root, use Python 3.12. The default target reads the two CSVs in memory with DuckDB. It uses no Snowflake credits.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r dbt/requirements.txt
.venv/bin/python verify_workbook.py
cd dbt
cp -n profiles.example.yml profiles.yml
../.venv/bin/dbt build --profiles-dir . --target local
```

The two staging views standardize balance and income fields. The [metrics view](dbt/models/quarterly_metrics.sql) joins on quarter and filing ID and finds the prior quarter by date. [Definitions](dbt/models/schema.yml) describe the formulas and limits. The workbook check reads cached results and independently scales the prior balances. D29 contains the inventory component only. The full net check runs in Python and SQL.

## Snowflake comparison

On December 18, all three views built and all 14 tests passed in both DuckDB and Snowflake. The [read-only comparison](snowflake_compare.sql) found zero differing rows against the unchanged ANALYTICS view. We checked 20 distinct quarters, 19 complete cycles and 15 year-over-year comparisons. Gross profit, working capital and cycle arithmetic passed. All eight Q3 day values matched Excel at two decimals.

| Quarter | Collection | Inventory | Payables | Cash cycle |
| --- | ---: | ---: | ---: | ---: |
| Q3 2025 | 57.61 | 135.90 | 26.17 | 167.34 |
| Q3 2026 | 59.25 | 118.90 | 28.63 | 149.52 |

Browser SSO failed. SYSADMIN lacked schema creation rights, so the database owner (ACCOUNTADMIN) ran the build in DBT_RADAR. No grants changed. The temporary key was removed and its empty slot verified. The local private key and profile for this run were deleted. Set up a narrower role and durable local authentication before repeating.

COMPUTE_WH was X-Small with 60-second auto-suspend. We confirmed suspension after the comparison. The successful build and comparison shared one resume under a minute. Estimated compute was about 0.017 credits assuming [Gen1 pricing](https://docs.snowflake.com/en/user-guide/warehouses-overview). Metering ended before suspension. Exact run credits remain unconfirmed. The 30-second limit applies to each statement.

From dbt/, set DBT_PROFILES_DIR to the directory containing your private profiles.yml and supply SF_ACCOUNT, SF_USER and SF_ROLE locally. Run `../.venv/bin/python cloud_build.py` with an authorized role. The pinned adapter ignores arbitrary profile session parameters, so this launcher sets and verifies the timeout on each connection and uses one thread. Run the comparison and suspend COMPUTE_WH immediately afterward. Gavin also confirmed 17 successful local steps in Terminal. Before another cloud run, reconcile metering and provision a dedicated role and local key-pair authentication.

## Exercise 1 · September 30, 2025

Open [Fastenal’s quarterly filing](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm). Find the consolidated balance sheets and use the September 30, 2025 column. Write the amounts in millions of dollars.

| Balance | What it means | Your value |
|---|---|---|
| Trade accounts receivable, net | Money customers still owe Fastenal | ___ |
| Inventories | Goods Fastenal holds for sale | ___ |
| Accounts payable | Money Fastenal still owes suppliers | ___ |

Add receivables and inventory, then subtract payables. Why subtract supplier bills? Suppliers have effectively financed that part of the inventory until payment comes due.

Check your total against “Trade working capital, net” in the filing. This is the amount tied up on one date. To measure the change, repeat the calculation for September 30, 2024 using the working capital comparison table and subtract the earlier total.

## Exercise 2 · Check your answer with Python

Run `python3 fastenal.py` from this folder. It reads [three saved SEC records](fastenal_q3_2025.json). Find each `val` (whole dollars) and divide by one million to compare with the filing. The expected total is used only after the calculation.

To download the records again, replace the example contact with your own in Terminal. No extra packages are needed.

```sh
SEC_USER_AGENT='Your Name you@example.com' python3 fastenal.py --refresh
```

The [script](fastenal.py) checks both the balance date and the filing ID because later reports can repeat the same balance. It saves the three rows only after the total matches. See [the handoff](HANDOFF.md) for the next exercise.

## Exercise 3 · Five years of balances

Run `python3 history.py` to recalculate the 20 quarters in [quarterly.csv](quarterly.csv) offline. AR means accounts receivable. Net WC is net trade working capital. The file stores whole dollars and Terminal shows millions. For a live download use the same SEC_USER_AGENT setup as Exercise 2 with `history.py --refresh`. The date range is fixed from December 2021 through September 2026.

Compare September 2025 and September 2026. Subtract the older balance from the newer one in each column. The change in payables offsets part of the other two increases. These are changes in balances, not proof that customers paid more slowly.

## Exercise 4 · Sales, cost of sales and gross profit

Run `python3 -B income.py` to replay [income.csv](income.csv) or use the contact setup in Exercise 2 with `income.py --refresh` to download again. Run history.py first if rebuilding the balance file. Both tables use whole USD and match by quarter end and SEC filing ID.

Sales cover a period. Receivables are a snapshot on the last day. For Q1–Q3, filter by start and end to exclude cumulative figures. Q4 is the annual result minus the first nine months, so both filing IDs are stored. Revisions to earlier quarters could affect this residual. Check sales minus cost against gross profit for every row. Divide gross profit by sales for gross margin.

Compare Q3 2026 against Q3 2025 in the [filing](https://www.sec.gov/Archives/edgar/data/815556/000081555626000049/fast-20260930.htm). What might explain faster receivables growth besides overdue payments?

## Independent period checks

checks.py compares sales and gross profit with standalone quarterly columns from Fastenal earnings releases, including the prior-year comparisons in the last three sources.

- [Q4 2021](https://www.sec.gov/Archives/edgar/data/815556/000081555622000003/ex_99112312021earningsrele.htm)
- [Q4 2023](https://www.sec.gov/Archives/edgar/data/815556/000081555624000002/ex_99112312023earningsrele.htm)
- [Q3 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555625000116/ex_99109302025earningsrele.htm)
- [Q4 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555626000003/ex_99112312025earningsrele.htm)

Q4 rows have is_derived=True. Q4 2021 sales are $1,531.9M by subtraction versus $1,531.8M published. Gross profit matches at $712.9M. Rounding is plausible but unconfirmed. Keep the residual for annual consistency and warn only for this specific difference. The September 2021 filing ID is fixed because it predates the balance table. When forecasting use filing dates before the forecast cutoff and keep later comparative data out of model inputs.

## Exercise 5 · SQL cash cycle

Run `python3 -B ratios.py` from this folder. Python loads the two saved CSVs into temporary SQLite tables. Read [ratios.sql](ratios.sql) from top to bottom. The join matches quarter end and filing ID. LAG reads the preceding row in date order. The date check runs first so a missing quarter cannot silently extend the average.

December 2021 has no opening balances in the extract, so only its margin is available. Total sales approximate credit sales and cost of sales approximates purchases. Use the actual days in each quarter. The December 2021 sales exception is documented above.

## Local forecast and historical check

Run `sh run_local.sh` from the repository root with the dependencies above. It builds three DuckDB views, runs 14 tests, then generates [12 scenarios by quarter](outputs/forecast.csv) and [42 historical predictions](outputs/backtest.csv). All passed locally December 18, including the same-day filing rejection and break-even check. See [design locked before scoring](FORECAST.md). Only the original tests have run in Snowflake.

The October 20 cutoff uses the October 19 filing. Base sales growth is 13.53%. For Q4 2026 that implies $2,301.64M sales, $1,020.26M gross profit and $3,066.24M average trade working capital, up $146.84M from Q3. Holding other drivers constant would require reducing projected inventory days by 10.54 from 141.45 to 130.91 to offset that increase. Service impact is unknown. Slower and faster growth imply $11.80M and $281.89M extra respectively.

The one-quarter average absolute funding error of $127.36M is nearly as large as that base increase. Use the scenarios for planning with considerable uncertainty. Errors below are mean absolute errors. Growth and margin use percentage points, the next three columns use days, and average working capital uses USD millions. CSV errors are forecast minus actual.

| Quarters ahead | Cases | Growth | Margin | DSO | DIO | DPO | Average WC |
|---|---|---|---|---|---|---|---|
| 1 | 12 | 3.16 | 0.46 | 0.91 | 10.60 | 1.08 | 127.36 |
| 2 | 11 | 4.29 | 0.49 | 0.86 | 9.53 | 1.12 | 121.82 |
| 3 | 10 | 5.31 | 0.52 | 0.66 | 8.79 | 1.19 | 114.98 |
| 4 | 9 | 6.24 | 0.52 | 0.58 | 8.32 | 1.19 | 108.83 |

Different horizons cover different samples. The historical $153M and $243M comparisons are two selected scenarios, not bounds. The four-quarter mean mixes seasons. Both benchmarks now have local regression checks, and sequence and comparison counts allow consecutive additions.
