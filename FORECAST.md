# Local Forecast Design & Backtest Specification

*Locked December 18, 2026 — finalized prior to backtest scoring.*

## Forecast Horizon & Cutoff Rules

- **Origin & Horizon:** Forecast the next **four calendar quarters** starting from the day after each origin filing date.
- **Point-in-Time Eligibility:** Require **eight consecutive filings strictly before the cutoff date** (excluding same-day filings to prevent look-ahead bias), with prior opening balances available for all four reference quarters.

## Driver Assumptions & Scenarios

- **Base Sales Growth:** Apply trailing four-quarter sales growth (versus the preceding four quarters) to each year-ago reference quarter's sales.
- **Base Margin & Working Capital Ratios:** Repeat the corresponding year-ago reference quarter's gross margin, DSO, DIO, and DPO to preserve seasonal structure.
- **Illustrative Growth Scenarios:** Downside and upside scenarios shift sales growth by **−5** and **+5 percentage points**, respectively, holding all other drivers constant.

## Core Formulas

- **Average Trade Working Capital:**
  `(Sales × DSO + Cost of Sales × (DIO − DPO)) / Target Calendar Days`
- **Incremental Funding Requirement:** Compare each forecast quarter's average working capital directly against the origin quarter's average (never sum incremental changes across quarters).
- **Required Inventory Reduction (Break-Even):** Divide positive excess funding by daily projected cost of sales to find the inventory-day reduction needed to keep average working capital flat. *Service-level feasibility is unknown from SEC filings alone.*

## Backtest Evaluation & Limitations

- Score the frozen base case at each horizon (1 to 4 quarters ahead) using **Mean Absolute Error (MAE)** in percentage points (growth, margin), days (DSO, DIO, DPO), and USD millions (average working capital).
- Overlapping multi-quarter forecasts are statistically dependent, and sample sizes shrink at longer horizons.
- This is a historical replay of the available SEC filing sample, with no independent archive of subsequent financial restatements or revisions.
