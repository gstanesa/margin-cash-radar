# Margin & Cash Radar: Fastenal Working Capital Analysis

A financial analytics case study examining **Fastenal's** working capital efficiency, profitability, and Q4 2026 funding requirements using 20 quarters of public SEC filings (Q4 2021 through Q3 2026).

**Core Business Question:** How much additional average trade working capital could Q4 2026 sales growth require if inventory days rebound toward prior-year levels, and how much weight should Finance place on a driver-based forecast?

[Fastenal Q4 funding dashboard](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalDashboard_17977031129100/FastenalQ4funding) · [Compare Fastenal, Grainger and MSC in Tableau](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalGraingerandMSCWorkingCapitalandInventory/WorkingcapitalDistributorcomparison)

**Quick Links:** [Executive Memo](MEMO.md) · [Memo PDF](MEMO.pdf) · [Metric definitions](dbt/models/schema.yml) · [Tableau Dashboard (.twbx)](tableau/Fastenal%20Dashboard.twbx) · [Dashboard Verification](tableau/README.md) · [Interactive Scenario Page (HTML)](outputs/scenario.html) · [Forecast Methodology](FORECAST.md) · [Excel Reconciliation](outputs/lesson-05/Fastenal-Completed.xlsx)

*Offline scenario preview generated in Python. The Tableau workbook is linked above.*

![Fastenal Q4 funding scenarios and historical forecast error](outputs/scenario.png)

> **Interactive preview:** Open [`tableau/Fastenal Dashboard.twbx`](tableau/Fastenal%20Dashboard.twbx) in Tableau Public Desktop, or download [`outputs/scenario.html`](outputs/scenario.html) and open it locally in any browser to test all five driver sliders offline. Try setting Inventory Days to **124.46** to view the seasonal-rise scenario.

## Key Findings at a Glance

**Plan around Q3’s average investment and stress-test a full inventory rebound.** The model’s +$146.84M scenario assumes a 22.55-day increase in inventory days. Across the four available Q3-to-Q4 transitions (2022–2025), the increases were 10.40, 3.74, 12.45 and 5.56 days. Replaying those changes at projected Q4 sales and costs gives −$115.17M to +$6.22M versus Q3. These examples do not bound future outcomes.

- **Q3 2026 Efficiency Shift:** Fastenal's cash conversion cycle fell **17.82 days** year over year (from **167.34** to **149.52** days), led by a **17.00-day** decline in inventory days (**135.90** to **118.90**).
- **Hypothetical Funding Benchmarks vs. Actual Growth:** At Q3 2026 operating volume, holding Q3 2025 efficiency ratios constant would have required **$243.41M** more average trade working capital (**$153.49M** using the prior four-quarter mean). These are hypothetical benchmark comparisons, not actual cash savings or cash inflows. Actual average trade working capital **increased $191.15M** year over year to **$2,919.40M** (quarter-end: **$2,946.0M**).
- **Q4 2026 Funding Scenarios (at 13.53% Base Growth):** Repeating Q4 2025 inventory days (**141.45**) implies **+$146.84M** in additional average funding required. Applying last year's Q3-to-Q4 seasonal rise (**+5.56 days** to **124.46**) implies **$89.82M less** average funding required. Base break-even inventory is **130.91 days** (approximately **$13.93M** per inventory day).
- **Backtest Reliability:** Across 12 next-quarter historical cases, a simple flat carry-forward benchmark missed by **$55.05M** MAE compared with **$127.36M** MAE for the driver-based model. Finance should anchor near-term planning on the simpler benchmark and use the driver model to stress-test inventory sensitivity.

**Tools & Verification:** Python (SEC EDGAR extraction), Excel (reconciliation), SQL, Snowflake, dbt (3 models, 14 automated tests), Tableau, and Git/GitHub. The original cloud build matched the existing Snowflake view across 20 quarters and eight Excel day values to two decimals. Subsequent benchmark test revisions ran locally only.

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

| Driver | Reduction in average funding vs. benchmark ($M) |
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

## Technical Architecture & Local Reproduction

1. **Extraction (`fastenal.py`, `history.py`, `income.py`, `checks.py`):** Pulls 20 quarters of SEC Company Facts (Dec 2021 through Sep 2026), validates `Sales - Cost of Sales = Gross Profit`, derives Q4 as annual minus nine months, and cross-checks standalone quarters against SEC earnings releases.
2. **Transformation & Testing (`dbt/`):** Three dbt models (`stg_balances`, `stg_income`, `quarterly_metrics`) yield 20 unique quarters, 19 complete cash cycles, and 15 year-over-year comparisons, validated by 14 automated tests.
3. **Forecasting & Presentation (`forecast.py`, `scenario_page.py`, `tableau/`):** Python generates 12 scenario rows, 42 historical predictions and the offline page. Tableau uses a separate static extract.

### Run Locally (DuckDB, No Cloud Credits Required)

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r dbt/requirements.txt
.venv/bin/python verify_workbook.py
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
.venv/bin/python scenario_page.py
```

## Known Limitations & Open Items

- **Q4 2021 sales discrepancy ($100,000):** Derived Q4 2021 sales are **$1,531.9M** versus **$1,531.8M** published in the earnings release (gross profit matches at **$712.9M**). Rounding is plausible but unconfirmed; the residual is retained for annual consistency.
- **Tableau Public** — The published dashboard uses a static October 20, 2026 snapshot. The exported package passed the 124.46-day test and undo in Tableau Public Desktop.
- **Snowflake operational follow-ups:** Exact cloud credit metering reconciliation and setup of a dedicated narrower Snowflake role with durable local key-pair authentication remain open prior to any future cloud rerun. Never build with ACCOUNTADMIN.
- **Service-level risk:** Public SEC filings cannot determine safe minimum inventory levels, fill rates, or supplier lead times.

<details>
<summary><strong>Technical Appendix: Snowflake Verification & SEC Source Links</strong></summary>

### Snowflake Cloud Verification (December 18, 2026)
- Uses the `MARGIN_CASH_RADAR` database with `RAW` and `ANALYTICS` schemas ([`snowflake_metrics.sql`](snowflake_metrics.sql)).
- All 3 dbt views built and all 14 tests passed in both DuckDB and Snowflake; [`snowflake_compare.sql`](snowflake_compare.sql) confirmed zero differing rows against the unchanged `ANALYTICS` view across 20 quarters, 19 cycles, and 15 YoY comparisons, matching Excel (`C19:D22`) at two decimals.
- Browser SSO failed and `SYSADMIN` lacked schema creation rights, so the build ran isolated in `DBT_RADAR` under the database owner (`ACCOUNTADMIN`) with no grant changes; the temporary key and local profile were removed afterward.
- `COMPUTE_WH` (X-Small, 60-second auto-suspend) was confirmed suspended after comparison (minimum estimate of 0.017 compute credits for one X-Small resume assuming [Gen1 pricing](https://docs.snowflake.com/en/user-guide/warehouses-overview); exact metering remains unconfirmed). A 30-second statement timeout applies per query via `dbt/cloud_build.py`.

### Independent SEC Filing & Earnings Release Checks

The Q3 2026 Form 10-Q matches the CSV for net receivables ($1,615.2M), inventory ($1,776.6M) and payables ($445.8M). Their quarter-end net is $2,946.0M.
- [Q3 2025 10-Q](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm) · [Q3 2026 10-Q](https://www.sec.gov/Archives/edgar/data/815556/000081555626000049/fast-20260930.htm)
- Standalone quarterly checks in `checks.py`: [Q4 2021](https://www.sec.gov/Archives/edgar/data/815556/000081555622000003/ex_99112312021earningsrele.htm) · [Q4 2023](https://www.sec.gov/Archives/edgar/data/815556/000081555624000002/ex_99112312023earningsrele.htm) · [Q3 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555625000116/ex_99109302025earningsrele.htm) · [Q4 2025](https://www.sec.gov/Archives/edgar/data/815556/000081555626000003/ex_99112312025earningsrele.htm)

### Additional Project Scripts & References
- `fastenal.py` (`--refresh` with `SEC_USER_AGENT`), `history.py`, `income.py`, `ratios.py` / `ratios.sql` (SQLite verification), `verify_workbook.py`, and [`outputs/lesson-05/Fastenal.xlsx`](outputs/lesson-05/Fastenal.xlsx) (template).

</details>
