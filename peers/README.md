# Fastenal, Grainger and MSC Industrial

[Live Tableau comparison](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalGraingerandMSCWorkingCapitalandInventory/WorkingcapitalDistributorcomparison) · [20-quarter trends](comparison.html) · [Quarterly metrics](metrics.csv) · [Filing IDs and inputs](filings.csv)

Download the HTML and open it locally. Select any of the five measures. The horizontal axis uses actual period ends. Figures reflect filings available December 19, 2026. This historical comparison is separate from the October 20 Fastenal forecast.

## Did Fastenal improve relative to peers?

Inventory days fell year over year at all three distributors. Fastenal recorded the largest drop but still held the most inventory relative to daily cost of sales. Its higher gross margin also matters when evaluating the trade-off. Three companies cannot establish an industry trend or a safe inventory target.

| Latest quarter | Gross margin | Inventory days | Prior-year days | Cash cycle days |
|---|---:|---:|---:|---:|
| [Fastenal, Sep 30](https://www.sec.gov/Archives/edgar/data/815556/000081555626000049/fast-20260930.htm) | 44.85% | 118.90 | 135.90 | 149.52 |
| [Grainger, Sep 30](https://www.sec.gov/Archives/edgar/data/277135/000027713526000090/gww-20260930.htm) | 38.81% | 67.82 | 74.53 | 82.70 |
| [MSC Industrial, Aug 29](https://www.sec.gov/Archives/edgar/data/1003078/000100307826000110/msm-20260829.htm) | 40.64% | 97.51 | 100.91 | 100.78 |

MSC sells some receivables under a receivables purchase agreement. That can lower reported collection days and the cash cycle. Grainger reports trade payables under current liabilities despite the broad XBRL tag. Product mix, pricing, accounting policies and fiscal calendars also limit comparisons. No adjustments for receivable sales or mix are assumed.

## Reproduce locally

From the repository root with the project's dbt environment installed, run `.venv/bin/python peers/build.py`. This uses the checked-in USD inputs and a temporary DuckDB database. It runs the original checks plus the opt-in peer model and three additional tests, then exports the metrics and portable dashboard. No Snowflake login is required.

To reconstruct inputs, set SEC_USER_AGENT locally to a descriptive name and contact address and run `.venv/bin/python peers/extract.py` first. The SEC Company Facts snapshot window is fixed. Later revisions to the feed can change results. Review input diffs before accepting a refresh.

- SEC Company Facts uses each company's original 10-Q or 10-K accession. Standalone interim flows come from the quarter itself. Fiscal Q4 subtracts the preceding nine months from the annual total. The Fastenal Q4 2021 sales difference of $100,000 remains unresolved.
- Each company has one opening observation plus 20 full periods. The extra opening balance enables Fastenal's first average here. The original model still has 19 complete cycles. The peer build checks all 19 overlapping cycles and all 20 Fastenal quarter-end totals.
- See [metric definitions](../dbt/models/schema.yml). Opening balances use the same issuer and the prior fiscal close. MSC's 14-week quarter ending September 3, 2022 uses 98 days. The other MSC periods use 91. Monetary columns are USD and margin is in percentage points.

## Tableau inventory scenario

Open the live dashboard above or download [Distributor Comparison.twbx](Distributor%20Comparison.twbx) and open it in Tableau Desktop. The embedded extract holds the latest quarter for each company. The charts stay fixed while **Inventory days removed** changes the Fastenal scenario.

At Fastenal’s Q3 2026 volume, **one inventory day represents $14.77M** ($1,358.6M of cost of sales divided by 92 days). The Q4 forecast uses projected cost of sales of $1,281.38M over 92 days, or **$13.93M per day**.

Holding other drivers fixed, five fewer days would reduce estimated average funding needs by $73.84M and ten by $147.67M. These scenarios use unrounded daily costs. Check fill rates, stockouts and delivery times before cutting inventory. The financial data alone cannot establish a safe reduction.
