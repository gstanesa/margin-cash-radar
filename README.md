# Margin & Cash Radar | Fastenal and distributor peers

**How much more money could Fastenal tie up in day-to-day operations as sales grow?** I used 20 quarters of public filings to estimate how much funding goes into inventory and unpaid customer invoices after allowing for supplier credit.

**For next quarter, start with Q3’s average working capital.** Across 12 historical forecasts, carrying forward the previous quarter’s average missed by $55.05M on average, compared with $127.36M for the model. I’d use the model to stress-test inventory decisions. If inventory days return to last year’s Q4 level, Fastenal could need **$146.84M more** on average. Check delivery times and product availability before cutting stock.

**Tools** · Python · SQL · Snowflake · dbt · DuckDB · Excel · Tableau · Git/GitHub

[Fastenal Q4 funding dashboard](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalDashboard_17977031129100/FastenalQ4funding) · [Compare Fastenal, Grainger and MSC in Tableau](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalGraingerandMSCWorkingCapitalandInventory/WorkingcapitalDistributorcomparison)

[Executive memo (PDF)](MEMO.pdf) · [Read online](MEMO.md) · [Forecast method](FORECAST.md) · [Peer benchmarks](peers/README.md)

Independent analysis of public SEC filings. No affiliation with Fastenal, Grainger or MSC Industrial.

## Key Findings at a Glance

The full rebound would add 22.55 inventory days. In the four previous Q3-to-Q4 transitions, inventory days rose by just 3.74 to 12.45 days. Replaying those increases at projected Q4 costs gives changes of −$115.17M to +$6.22M versus Q3. These examples illustrate why the full rebound is a stress case.

- **Working capital.** Fastenal’s cash conversion cycle shortened by 17.82 days year over year. Inventory days fell by 17, but customers took 1.64 days longer to pay.
- **Funding comparison.** At Q3 2026 sales and cost volume, Fastenal required **$243.41M less** average trade working capital than the Q3 2025 ratios imply. The difference was $153.49M using the previous four quarters’ average ratios. Actual average investment rose $191.15M to $2,919.40M. Neither estimate measures cash savings.
- **Try the Q4 dashboard.** Move inventory days from 141.45 to 124.46 to replay last year’s seasonal rise. The scenario moves from $146.84M more funding to $89.82M less versus Q3. Break-even is 130.91 days, holding other inputs fixed.

## Peer benchmark

| Distributor · 2026 quarter end | Gross margin | Inventory days | Cash conversion cycle (days) |
|---|---:|---:|---:|
| Fastenal · Sep 30 | 44.85% | 118.90 | 149.52 |
| Grainger · Sep 30 | 38.81% | 67.82 | 82.70 |
| MSC Industrial · Aug 29 | 40.64% | 97.51 | 100.78 |

Fastenal earned the highest gross margin of the three while carrying the most inventory relative to daily cost of sales. Before targeting a peer’s lower inventory days, check whether customers would still receive orders on time.

MSC’s earlier fiscal close and sales of receivables complicate comparisons of collection days. Grainger’s XBRL tag covers current and noncurrent trade payables, but its [balance sheet](https://www.sec.gov/Archives/edgar/data/277135/000027713526000090/gww-20260930.htm) classifies the reported amount as current.

[Explore the 20-quarter comparison, Tableau workbook and sources](peers/README.md)

## Q3 2026 Working Capital Breakdown

| Metric | Q3 2025 | Q3 2026 | YoY Change |
|---|---:|---:|---:|
| Collection days (DSO) | 57.61 | 59.25 | +1.64 days |
| Inventory days (DIO) | 135.90 | 118.90 | -17.00 days |
| Payables days (DPO) | 26.17 | 28.63 | +2.46 days |
| **Cash conversion cycle (CCC)** | **167.34** | **149.52** | **-17.82 days** |

Estimated difference in average trade working capital required at Q3 2026 sales and cost volume compared with Q3 2025 ratios:

| Driver | Funding difference ($M) · positive means less required, negative means more |
|---|---:|
| Receivables | -43.92 |
| Inventory | +250.93 |
| Payables | +36.40 |
| **Net** | **+243.41** |

*Notes:* Collection-day changes are multiplied by daily sales; inventory- and payable-day changes are multiplied by daily cost of sales (approximating purchases) using unrounded ratios. Using the preceding four-quarter mean ratios (Q3 2025 through Q2 2026) yields **$153.49M** at the same Q3 2026 volume. These benchmarks do not prove faster physical inventory turnover or realized cash savings, as pricing, product mix, and payment timing can also shift day ratios.

## Q4 2026 Forecast & Backtest Evaluation

Forecast inputs were frozen on **October 20, 2026** (after the October 19 Q3 filing) using trailing four-quarter sales growth (**13.53%** base) and prior-year seasonal ratios. The full-rebound stress case (the frozen model’s `base` row) projects **$2,301.64M** sales, **$1,020.26M** gross profit, **$1,281.38M** cost of sales, and **$3,066.24M** average working capital. See [`FORECAST.md`](FORECAST.md) for the locked pre-scoring design.

### Sales Growth Sensitivity (Holding Inventory at 141.45 Days)

| Scenario | Q4 Sales Growth | Sales ($M) | Gross Profit ($M) | Avg. Working Capital ($M) | Difference vs. Q3 ($M) |
|---|---:|---:|---:|---:|---:|
| Downside | 8.53% | 2,200.27 | 975.33 | 2,931.20 | +11.80 |
| **Full rebound at central growth** | **13.53%** | **2,301.64** | **1,020.26** | **3,066.24** | **+146.84** |
| Upside | 18.53% | 2,403.01 | 1,065.20 | 3,201.29 | +281.89 |

### Historical Backtest: Driver Model vs. Carry-Forward Benchmarks

Mean absolute errors (MAE) in USD millions across 42 point-in-time historical predictions ([`outputs/backtest.csv`](outputs/backtest.csv)). Scaled carry multiplies prior average working capital by forecast sales divided by latest sales.

| Horizon | Cases | Driver Model ($M) | Flat Carry ($M) | Scaled Carry ($M) |
|---|---:|---:|---:|---:|
| 1 quarter | 12 | 127.36 | 55.05 | 106.31 |
| 2 quarters | 11 | 121.82 | 94.84 | 130.14 |
| 3 quarters | 10 | 114.98 | 130.28 | 144.84 |
| 4 quarters | 9 | 108.83 | 172.63 | 111.88 |

### Driver-Level Errors (MAE)

| Horizon (Quarters) | Cases | Growth (pp) | Margin (pp) | DSO (days) | DIO (days) | DPO (days) | Avg. WC ($M) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 12 | 3.16 | 0.46 | 0.91 | 10.60 | 1.08 | 127.36 |
| 2 | 11 | 4.29 | 0.49 | 0.86 | 9.53 | 1.12 | 121.82 |
| 3 | 10 | 5.31 | 0.52 | 0.66 | 8.79 | 1.19 | 114.98 |
| 4 | 9 | 6.24 | 0.52 | 0.58 | 8.32 | 1.19 | 108.83 |

**Analytical Takeaway:** Inventory had the largest next-quarter error among the three day ratios (**10.60 days**). The backtest does not quantify its share of total funding error. Overlapping multi-quarter observations are dependent, sample sizes vary by horizon, filing cutoffs exclude same-day reports, and no independent restatement archive was available.

## Where to look

[Source data](data/) · [Python scripts](scripts/) · [SQL queries](sql/) · [dbt](dbt/) · [Results](outputs/)

- [Python extraction](scripts/history.py) and [Excel reconciliation](outputs/lesson-05/Fastenal-Completed.xlsx)
- [Snowflake SQL](sql/snowflake_metrics.sql) and [comparison query](sql/snowflake_compare.sql)
- [dbt definitions](dbt/models/schema.yml), [models](dbt/models/) and [tests](dbt/tests/)
- [Forecast code](scripts/forecast.py) and [historical predictions](outputs/backtest.csv)
- [Q4 Tableau workbook](tableau/Fastenal%20Dashboard.twbx) · [Peer workbook](peers/Distributor%20Comparison.twbx) · [Dashboard checks](tableau/README.md)

### Offline Q4 scenario preview

[Download the interactive HTML](outputs/scenario.html) to change all five assumptions locally. The Python preview below shows the full-rebound stress case.

![Q4 full-rebound stress case and historical forecast error](outputs/scenario.png)

## Technical Architecture & Local Reproduction

1. **Extraction (`scripts/fastenal.py`, `scripts/history.py`, `scripts/income.py`, `scripts/checks.py`):** Pulls 20 quarters of SEC Company Facts (Dec 2021 through Sep 2026), validates `Sales - Cost of Sales = Gross Profit`, derives Q4 as annual minus nine months, and cross-checks standalone quarters against SEC earnings releases.
2. **Transformation and testing.** The original Fastenal build passed with **3 views and 14 tests** in Snowflake and DuckDB. The expanded [peer build](peers/README.md) passed with **4 views and 17 tests** locally in DuckDB. The peer model and revised funding benchmark checks have only run locally.
3. **Forecasting & Presentation (`scripts/forecast.py`, `scripts/scenario_page.py`, `tableau/`):** Python generates 12 scenario rows, 42 historical predictions and the offline page. Tableau uses a separate static extract.

### Run Locally (DuckDB, No Cloud Credits Required)

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r dbt/requirements.txt
.venv/bin/python scripts/verify_workbook.py
cd dbt
cp -n profiles.example.yml profiles.yml
../.venv/bin/dbt build --profiles-dir . --target local
cd ..
```

Regenerate the local forecast and backtest outputs:

```sh
sh run_local.sh
```

Regenerate the static PNG and offline HTML scenario snapshot (requires `altair==5.5.0` and `vl-convert-python==1.9.0` in `.venv`):

```sh
.venv/bin/python scripts/scenario_page.py
```

## Known Limitations & Open Items

- **Q4 2021 sales discrepancy ($100,000):** Derived Q4 2021 sales are **$1,531.9M** versus **$1,531.8M** published in the earnings release (gross profit matches at **$712.9M**). Rounding is plausible but unconfirmed; the residual is retained for annual consistency.
- **Funding timing.** Average investment cannot establish peak borrowing needs. Q3 ended at $2,946.0M, above the quarterly average of $2,919.40M.
- **Tableau Public.** Both dashboards use static extracts. The forecast uses October 20 inputs. The peer comparison uses the latest quarter per company in the December 19 snapshot.
- **Snowflake.** Exact credit reconciliation remains open. Future cloud builds require a limited development role and durable local authentication.
- **Service-level risk:** Public SEC filings cannot determine safe minimum inventory levels, fill rates, or supplier lead times.

<details>
<summary><strong>Technical Appendix: Snowflake Verification & SEC Source Links</strong></summary>

### Snowflake Cloud Verification (December 18, 2026)
- Uses the `MARGIN_CASH_RADAR` database with `RAW` and `ANALYTICS` schemas ([`sql/snowflake_metrics.sql`](sql/snowflake_metrics.sql)).
- The isolated `DBT_RADAR` build used `ACCOUNTADMIN`. The [comparison query](sql/snowflake_compare.sql) found no differences against `ANALYTICS` across 20 quarters, 19 complete cycles and 15 year-over-year comparisons. Eight Q3 day values matched Excel to two decimals.
- The temporary key and local profile were removed and the X-Small warehouse was suspended. The [cloud launcher](dbt/cloud_build.py) now rejects administrator roles.

### Independent SEC Filing & Earnings Release Checks

The Q3 2026 Form 10-Q matches the CSV for net receivables ($1,615.2M), inventory ($1,776.6M) and payables ($445.8M). Their quarter-end net is $2,946.0M.
- [Q3 2025 10-Q](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm) · [Q3 2026 10-Q](https://www.sec.gov/Archives/edgar/data/815556/000081555626000049/fast-20260930.htm)
- Standalone quarterly checks in `scripts/checks.py`: [Q4 2021](https://www.sec.gov/Archives/edgar/data/815556/000081555622000003/ex_99112312021earningsrele.htm) · [Q4 2023](https://www.sec.gov/Archives/edgar/data/815556/000081555624000002/ex_99112312023earningsrele.htm) · [Q3 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555625000116/ex_99109302025earningsrele.htm) · [Q4 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555626000003/ex_99112312025earningsrele.htm)

### Additional Project Scripts & References
- `scripts/fastenal.py` (`--refresh` with `SEC_USER_AGENT`), `scripts/history.py`, `scripts/income.py`, `scripts/ratios.py` / `sql/ratios.sql` (SQLite verification), `scripts/verify_workbook.py`, and [`outputs/lesson-05/Fastenal.xlsx`](outputs/lesson-05/Fastenal.xlsx) (template).

</details>
