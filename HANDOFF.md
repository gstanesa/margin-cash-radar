# Margin and Cash Radar | December 17, 2026 | Kickoff

Gavin is learning Python, dbt, Snowflake and Hex. Explain unfamiliar terms and give him one check he can do himself in each 30–60 minute session. Target January 6, 2027.

## Question

How much extra cash would Fastenal have tied up in inventory and unpaid customer bills, after subtracting supplier bills, if sales grew next year? What inventory improvement would offset that increase without jeopardizing service?

## Current status

Gavin calculated $2,725.3 million by hand. The live Python fetch and offline replay matched all three balances for September 30, 2025. history.py pulled 20 quarters into quarterly.csv. September 2025 is the manual anchor. Next compare receivables growth against sales before drawing conclusions about collections.

## First session

Use Fastenal’s [September 2025 quarterly filing](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm). Find receivables, inventory and accounts payable. Reproduce the reported $2,725.3 million net trade working capital using the three balances. Then check whether Python can retrieve the same values from SEC Company Facts. Save dates, units and filing identifiers. Explain any mismatch before expanding.

## Later milestones

Build tested SQL models with dbt in Snowflake. Compare a simple forecast with actual outcomes using only information available at each forecast date. Export a snapshot for one Hex scenario page and a short management memo. Keep average investment separate from quarter-end balances. Evaluate cached AI extraction of management explanations before attempting a small read-only agent.

## Roles and handoff

Gavin owns decisions and verifies results. Codex implements and explains changes. Claude reviews calculations and code. Muse tracks milestones and turns feedback into the next small task.

Each update should state what changed, evidence checked, open issues and next task. Share only the latest version plus any relevant public code or outputs.
