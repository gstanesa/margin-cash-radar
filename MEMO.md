# How much should Fastenal plan for in Q4?

Finance and Operations · December 18, 2026 · USD millions unless noted

## Start with Q3’s $2,919.40M average

I’d start there and check how much inventory is actually on order before setting aside another $146.84M. That increase assumes inventory days go all the way back to last year’s Q4 level. In the last four years, they’ve never jumped that much from Q3 to Q4.

I’d also be careful about cutting stock just to get closer to a competitor’s numbers. If a customer needs a part today, can we still get it to them? I’d check how often we fill orders on time, which items run out and how long suppliers take to restock them.

## Why I’d use the simpler forecast

I went back through 12 quarters and compared two ways to estimate the next quarter’s average working capital. Using the previous quarter’s average missed by $55.05M on average. My model missed by $127.36M. That’s close enough to the $146.84M scenario that I’d use it to test a risk rather than budget for that exact increase.

Inventory was the hardest timing measure to forecast. The average absolute error was 10.60 days for inventory, 0.91 days for collections and 1.08 days for payables. Sales growth missed by 3.16 percentage points and gross margin by 0.46 points.

## What changed in Q3?

| Measure in days | Q3 2025 | Q3 2026 | Change |
|---|---:|---:|---:|
| Customer collections | 57.61 | 59.25 | +1.64 |
| Inventory | 135.90 | 118.90 | -17.00 |
| Supplier payments | 26.17 | 28.63 | +2.46 |
| Cash conversion cycle | 167.34 | 149.52 | -17.82 |

At Q3 2026 sales and cost volume, Fastenal required $243.41M less average trade working capital than the Q3 2025 ratios imply. Inventory accounted for $250.93M less funding and supplier payment timing for $36.40M less. Slower collections added $43.92M back. Management has cited longer terms for larger customers, so the extra days alone don’t tell us invoices were overdue.

Using the previous four quarters’ average ratios gives $153.49M less, but mixes seasons. Neither comparison measures cash saved. Prices, product mix and payment timing can change the ratios even if products don’t move any faster.

As sales grew, average investment actually rose $191.15M year over year. Fastenal ended Q3 at $2,946.0M. Neither the average nor the closing balance tells us the peak amount needed during the quarter.

## How much does one inventory day matter?

My Q4 estimate uses $2,301.64M in sales and $1,020.26M in gross profit. That leaves $1,281.38M in cost of sales. Dividing by 92 days gives $13.93M per inventory day. I held sales, margin and payment timing fixed to isolate the effect of inventory.

| Inventory assumption | Days | Funding vs. Q3 |
|---|---:|---:|
| Hold at Q3 | 118.90 | -$167.21M |
| Repeat last year’s seasonal increase | 124.46 | -$89.82M |
| Break even with Q3 | 130.91 | $0.00M |
| Return to last year’s Q4 level | 141.45 | +$146.84M |

The break-even point is about 12.01 days above Q3. I used unrounded inputs for the calculations. A positive change means Fastenal needs more average funding. A negative change means it needs less.

## How big a jump would that be?

Getting to 141.45 days takes a 22.55-day increase. Here’s what happens if I apply each of the last four seasonal changes to Q3 2026 instead. These examples show what happened in specific years. Future results can fall outside them.

| Q3 to Q4 | Inventory days added | Funding vs. Q3 2026 |
|---|---:|---:|
| 2022 | 10.40 | -$22.35M |
| 2023 | 3.74 | -$115.17M |
| 2024 | 12.45 | +$6.22M |
| 2025 | 5.56 | -$89.82M |

## What if sales grow faster or slower?

Here I kept inventory at 141.45 days and changed only sales growth by five percentage points in either direction. At 13.53% growth, average working capital would reach $3,066.24M.

| Sales growth | Sales | Gross profit | Avg. working capital | Change vs. Q3 |
|---|---:|---:|---:|---:|
| 8.53% | 2,200.27 | 975.33 | 2,931.20 | +11.80 |
| 13.53% | 2,301.64 | 1,020.26 | 3,066.24 | +146.84 |
| 18.53% | 2,403.01 | 1,065.20 | 3,201.29 | +281.89 |

## What I’ll check when Q4 results come out

I’ll average Q3 and Q4 ending inventory, divide by Q4 cost of sales and multiply by 92. I’ll compare that result with 130.91 days, then update the break-even point using actual sales, margin, collections and supplier payments.

I froze the forecast on October 20, 2026, after the October 19 filing.

[Forecast scenarios](outputs/forecast.csv) · [Inventory scenarios](outputs/inventory_sensitivity.csv) · [Backtest](outputs/backtest.csv)
