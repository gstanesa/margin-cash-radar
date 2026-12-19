# Fastenal: Q4 2026 Working Capital & Funding Decision

**To:** Finance and Operations<br>
**Date:** December 18, 2026<br>
**Data Cutoff:** October 20, 2026 (following the Q3 2026 Form 10-Q filing)<br>
**Units:** All dollar amounts in USD millions; ratios in calendar days or percentages

## Executive Recommendation

**Review inventory coverage, fill rates, and supplier lead times before committing incremental Q4 2026 funding.** At projected Q4 sales of **$2,301.64M** (+13.53% year over year), gross profit of **$1,020.26M**, and cost of sales of **$1,281.38M**, Fastenal's average trade working capital requirement hinges on whether inventory days rebound toward last year's Q4 level or hold near Q3's lower run-rate:

- **Full-rebound stress case (141.45 days):** Implies **$146.84M** more average trade working capital required than Q3 ($3,066.24M total).
- **Seasonal-Rise Case (124.46 days):** Applying last year's Q3-to-Q4 seasonal increase (+5.56 days) to Q3's 118.90 days implies **$89.82M less** average funding required than Q3.
- **Break-Even Threshold (130.91 days):** The level of inventory days at which average funding stays flat versus Q3, holding other base drivers constant.

**Planning Guidance:** Anchor near-term liquidity planning on the simpler flat carry-forward benchmark (which missed by **$55.05M** MAE historically versus **$127.36M** for the driver-based model), and use the **+$146.84M** figure as a conservative stress case. Because public filings cannot determine safe minimum inventory levels or customer service risk, Operations should validate stock availability before altering purchase orders.

## Q3 2026 Performance & Working Capital Drivers

Fastenal's cash conversion cycle declined **17.82 days** year over year in Q3 2026, from **167.34** to **149.52** days, driven by a **17.00-day** drop in inventory days (**135.90** to **118.90**).

| Working Capital Metric | Q3 2025 | Q3 2026 | YoY Change |
|---|---:|---:|---:|
| Collection days (DSO) | 57.61 | 59.25 | +1.64 days |
| Inventory days (DIO) | 135.90 | 118.90 | -17.00 days |
| Payables days (DPO) | 26.17 | 28.63 | +2.46 days |
| **Cash conversion cycle (CCC)** | **167.34** | **149.52** | **-17.82 days** |

- **Estimated Difference in Average Funding Required:** At Q3 2026 sales and cost volume, Fastenal required **$243.41M** less average trade working capital than the Q3 2025 ratios imply. Inventory accounted for **+$250.93M** and payables timing/terms contributed **+$36.40M**, while slower collections offset **$43.92M** of that difference (management has cited larger customers with longer payment terms, which does not establish overdue payments). Using the preceding four-quarter mean ratios instead implies **$153.49M** less average funding required, though that baseline blends across seasons.
- **Actual Balance Growth & Interpretation Limits:** Actual average trade working capital **increased $191.15M** year over year to **$2,919.40M** (quarter-end balance: **$2,946.0M**) as sales expanded. The **$243.41M** and **$153.49M** figures are selected hypothetical benchmark comparisons, not statistical bounds, actual cash savings, or cash inflows. Pricing, product mix, and invoice timing can move day ratios without faster physical turnover.

## Q4 2026 Scenarios & Inventory Sensitivity

### Sales Growth Sensitivity (Holding Prior-Q4 Inventory at 141.45 Days)

| Q4 Sales Growth Scenario | Projected Sales | Gross Profit | Avg. Working Capital | Difference vs. Q3 |
|---|---:|---:|---:|---:|
| Downside (8.53%) | 2,200.27 | 975.33 | 2,931.20 | +11.80 |
| **Central growth (13.53%)** | **2,301.64** | **1,020.26** | **3,066.24** | **+146.84** |
| Upside (18.53%) | 2,403.01 | 1,065.20 | 3,201.29 | +281.89 |

*These illustrative cases vary sales growth alone (-5 and +5 percentage points from base).*

### Inventory Sensitivity (at Projected Sales of $2,301.64M)

The full rebound adds 22.55 days. The four Q3-to-Q4 increases from 2022 through 2025 were 10.40, 3.74, 12.45 and 5.56 days. Applying those unrounded changes to Q3 2026 implies changes of −$22.35M, −$115.17M, +$6.22M and −$89.82M respectively. These examples do not establish a forecast interval.

At projected cost of sales ($1,281.38M over 92 days), **each 1.0 inventory day equals approximately $13.93M** in average working capital funding:

- **Repeat prior Q4 (141.45 days):** **$146.84M** more average funding required vs. Q3.
- **Break-even threshold (130.91 days):** approximately **$0.00M** change at the unrounded threshold vs. Q3 (12.01 days above Q3's 118.90).
- **Repeat prior seasonal rise (124.46 days):** **$89.82M less** average funding required vs. Q3.
- **Hold Q3 level (118.90 days):** **$167.21M less** average funding required vs. Q3.

## Forecast Reliability & Model Weight

Across **12 next-quarter historical backtest cases**, repeating the prior quarter's average working capital missed by **$55.05M** MAE compared with **$127.36M** MAE for the driver-based model.

- **Primary Error Driver:** Inventory days produced the largest next-quarter error at **10.60 days** MAE, compared with **0.91 days** for collections and **1.08 days** for payables. Sales growth missed by **3.16 percentage points** and gross margin by **0.46 percentage points**.
- **Decision Use:** Rely on the simpler flat carry-forward benchmark for baseline near-term cash planning, and use the driver-based scenarios to evaluate funding exposure if inventory days shift. Historical forecast errors do not guarantee future accuracy.

## Next-Filing Verification Check

When Q4 2026 results are filed:
1. Calculate actual Q4 inventory days: `((Q3 Ending Inventory + Q4 Ending Inventory) / 2) / Q4 Cost of Sales * 92`.
2. Compare actual Q4 inventory days against the **130.91-day** break-even threshold, then recalculate that threshold using realized sales, gross margin, and collection/payable timing.

**Supporting Outputs:** [Forecast Scenarios](outputs/forecast.csv) · [Inventory Sensitivity](outputs/inventory_sensitivity.csv) · [Historical Backtest](outputs/backtest.csv)
