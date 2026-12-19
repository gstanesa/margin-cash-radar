# Fastenal Dashboard: Reviewer Verification Guide

[Open the live Tableau dashboard](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalDashboard_17977031129100/FastenalQ4funding) or open [`Fastenal Dashboard.twbx`](Fastenal%20Dashboard.twbx) in **Tableau Public Desktop**. This is the single canonical review workbook and contains a static four-row Hyper extract. The separate readable inputs are in [`Funding.csv`](Funding.csv). All parameters and calculated fields below come directly from the packaged workbook.

## Interactive Verification Steps

1. **Confirm default launch values:** Verify projected sales **$2,301.64M**, gross profit **$1,020.26M**, average working capital **$3,066.24M**, additional funding required **+$146.84M**, and break-even inventory **130.91 days**.
2. **Test the inventory parameter:** Move only the **Inventory days** slider near **124.46**, then use the small arrows for 0.01-day adjustments. Confirm additional funding updates to approximately **-$89.82M** ($89.82M less average funding required) while the three reference bars remain fixed. Undo each adjustment and check for +$146.84M. Close without saving and reopen to check the default again. The inventory control changes only the first row. The numbered labels preserve the reference order in the packaged extract.
3. **Cross-check against CSV outputs and backtest reliability:** Compare results with [`outputs/inventory_sensitivity.csv`](../outputs/inventory_sensitivity.csv) and [`outputs/backtest.csv`](../outputs/backtest.csv). Across 12 next-quarter historical cases, the driver-based model averaged **$127.36M** MAE versus **$55.05M** for flat carry-forward. Funding differences are estimated benchmark comparisons, and operational service impact is unknown.

> **Verification status:** The original slider produced error `C4E5AE8D`. On December 19 the exported workbook opened at the full-rebound stress case (+$146.84M). At 124.46 days it displayed $2,829.58M average investment and −$89.82M change. All three reference bars stayed fixed. Undo restored 141.451936 days. Inputs are frozen as of October 20, 2026.

## Workbook Parameters & Calculated Fields

**Default Parameters**
- Collection days = `58.823912`
- Sales growth (%) = `13.526727`
- Inventory days = `141.451936`
- Gross margin (%) = `44.32771`
- Payables days = `26.963409`

**Calculated Fields**
- `[Cost] = [Sales]-[Profit]`
- `[DIO] = IF [ReferenceDays]=0 THEN [Parameters].[Inventory] ELSE [ReferenceDays] END`
- `[Delta] = [Investment]-[CurrentWC]`
- `[Funding] = [Delta]+([DIO]-[Parameters].[Inventory])*[Cost]/[Days]`
- `[Investment] = ([Sales]*[Parameters].[Collection]+[Cost]*([Parameters].[Inventory]-[Parameters].[Payables]))/[Days]`
- `[Profit] = [Sales]*[Parameters].[Margin]/100`
- `[Sales] = [PriorSales]*(1+[Parameters].[Growth]/100)`
- `[Threshold] = [Parameters].[Payables]+([CurrentWC]*[Days]-[Sales]*[Parameters].[Collection])/[Cost]`
