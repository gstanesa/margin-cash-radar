# Fastenal Dashboard review

Open [Fastenal Dashboard.twbx](Fastenal%20Dashboard.twbx) in Tableau Public Desktop. This is the sole review copy. It includes a four-row Hyper extract. [Funding.csv](Funding.csv) provides readable inputs. The formulas below come directly from the packaged workbook.

## Check the interaction

1. At launch confirm sales 2,301.64, gross profit 1,020.26, average working capital 3,066.24, extra funding +146.84 (USD millions) and break-even inventory 130.91 days.
2. Change only Inventory days to 124.46 and press Return. Expect about −89.82 million extra funding. Check that the three reference bars stay fixed. Undo to reset.
3. Compare with [inventory scenarios](../outputs/inventory_sensitivity.csv) and [historical errors](../outputs/backtest.csv). The model missed by $127.36M versus $55.05M for flat carry across 12 next-quarter cases. Funding differences are hypothetical. Service impact is unknown.

The original slider produced C4E5AE8D. A one-step change and undo worked on the repaired source. Tableau then exported this package and logged dashboard layout on reopen. The exact 124.46 interaction still needs independent confirmation on the exported copy.

## Parameters and formulas

- Collection days = 58.823912
- Sales growth (%) = 13.526727
- Inventory days = 141.451936
- Gross margin (%) = 44.32771
- Payables days = 26.963409
- `[Cost] = [Sales]-[Profit]`
- `[DIO] = IF [ReferenceDays]=0 THEN [Parameters].[Inventory] ELSE [ReferenceDays] END`
- `[Delta] = [Investment]-[CurrentWC]`
- `[Funding] = [Delta]+([DIO]-[Parameters].[Inventory])*[Cost]/[Days]`
- `[Investment] = ([Sales]*[Parameters].[Collection]+[Cost]*([Parameters].[Inventory]-[Parameters].[Payables]))/[Days]`
- `[Profit] = [Sales]*[Parameters].[Margin]/100`
- `[Sales] = [PriorSales]*(1+[Parameters].[Growth]/100)`
- `[Threshold] = [Parameters].[Payables]+([CurrentWC]*[Days]-[Sales]*[Parameters].[Collection])/[Cost]`
