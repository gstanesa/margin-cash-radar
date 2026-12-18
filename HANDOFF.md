# Margin and Cash Radar | December 18, 2026 | Snowflake review

Gavin is learning Python, dbt, Snowflake and Hex. Explain unfamiliar terms and give him one check he can do himself in each 30–60 minute session. Target January 6, 2027.

## Question

How much extra cash would Fastenal have tied up in inventory and unpaid customer bills, after subtracting supplier bills, if sales grew next year? What inventory improvement would offset that increase without jeopardizing service?

## Current status

Gavin loaded 20 rows per table and queried the Snowflake metrics view. The Q3 day metrics agree with the completed Excel workbook. See README for the workbook links and dollar analysis. The published SQL uses the exact prior-year date instead of a four-row offset to avoid comparing the wrong quarters if a row is missing. A local DuckDB replay with adapted date syntax and table names returned 20 distinct quarters, 19 cycles and 15 year-over-year comparisons. The revised script still needs a Snowflake replay.

Claude should check filing matches, Q4 residuals, signs and units. Derived Q4 2021 sales exceed the release by $100,000. Keep that exception visible. Muse should track review findings and the next milestone. dbt adapters are installed locally. Models and automated tests come next, before forecasting.

Fastenal has 20 quarters of balances and income figures through September 2026. Gavin verified September 2025 net working capital by hand. Live SEC extraction and offline replay passed the gross profit identity for all 20 quarters. Q3 sales grew 15.5% year over year versus 19.9% for ending receivables. Management cites larger customers with longer payment terms. This does not establish late payment.

## Review checkpoint

Claude reviewed the extraction. Both scripts now check exact dates. Income checks cover filing links, Q4 flags and seven earnings-release comparisons. Six matched exactly. See README for the Q4 2021 sales exception. Next, compare average receivables relative to sales in Q3 2025 and Q3 2026.

## First session

Use Fastenal’s [September 2025 quarterly filing](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm). Find receivables, inventory and accounts payable. Reproduce the reported $2,725.3 million net trade working capital using the three balances. Then check whether Python can retrieve the same values from SEC Company Facts. Save dates, units and filing identifiers. Explain any mismatch before expanding.

## Later milestones

Build tested SQL models with dbt in Snowflake. Compare a simple forecast with actual outcomes using only information available at each forecast date. Export a snapshot for one Hex scenario page and a short management memo. Keep average investment separate from quarter-end balances. Evaluate cached AI extraction of management explanations before attempting a small read-only agent.

## Roles and handoff

Gavin owns decisions and verifies results. Codex implements and explains changes. Claude reviews calculations and code. Muse tracks milestones and turns feedback into the next small task.

Each update should state what changed, evidence checked, open issues and next task. Share only the latest version plus any relevant public code or outputs.
