# Margin & Cash Radar | December 19, 2026

## Current status

Core analysis complete. Tableau is the dashboard. Hex was skipped. The exported workbook passed the exact 124.46-day interaction, fixed reference bars and undo. Both memo pages reproduced from the current Markdown with identical PDF content streams and all 90 decimal values matching. Retain the offline HTML and PNG.

Before another cloud build, provision a narrower role and durable local authentication. Never build with ACCOUNTADMIN. Exact credit reconciliation and the Q4 2021 $100,000 sales discrepancy remain open. Rounding is unconfirmed. Peer companies, AI extraction and an agent are optional only after packaging.

Gavin is learning Python, dbt, Snowflake and Tableau. Explain unfamiliar terms and give him one check he can do himself in each 30–60 minute session. Target January 6, 2027.

## Question

How much extra cash would Fastenal have tied up in inventory and unpaid customer bills, after subtracting supplier bills, if sales grew next year? What inventory improvement would offset that increase without jeopardizing service?

## Current status

Live Snowflake replay against the existing view passed December 18. The exact prior-year join gave 15 comparisons across 20 distinct quarters and 19 cycles. The raw tables matched on 20 quarter and filing pairs. Checks covered quarter dates, USD units, filing dates, gross profit, working capital, cycle arithmetic and 12 date/amount types. All eight Q3 day values matched Excel. COMPUTE_WH was suspended successfully.

At Q3 2026 volume, the prior-year baseline implies $243.41M less average funding required (AR −43.92, inventory +250.93, AP +36.40). The previous four quarters’ mean days give $153.49M. Actual average investment rose $191.15M. Pricing, mix and payment timing remain possible explanations. Keep the Q4 2021 $100,000 sales difference open. Rounding is unconfirmed.

On December 18, all three views built and all 14 tests passed in both DuckDB and Snowflake. The [read-only comparison](snowflake_compare.sql) found zero differing rows against the unchanged ANALYTICS view. We checked 20 distinct quarters, 19 complete cycles and 15 year-over-year comparisons. Gross profit, working capital and cycle arithmetic passed. All eight Q3 day values matched Excel at two decimals.

| Quarter | Collection | Inventory | Payables | Cash cycle |
| --- | ---: | ---: | ---: | ---: |
| Q3 2025 | 57.61 | 135.90 | 26.17 | 167.34 |
| Q3 2026 | 59.25 | 118.90 | 28.63 | 149.52 |

Browser SSO failed. SYSADMIN lacked schema creation rights, so the database owner (ACCOUNTADMIN) ran the build in DBT_RADAR. No grants changed. The temporary key was removed and its empty slot verified. The local private key and profile for this run were deleted. Set up a narrower role and durable local authentication before repeating.

COMPUTE_WH was X-Small with 60-second auto-suspend. We confirmed suspension after the comparison. The successful build and comparison shared one resume under a minute. Estimated compute was about 0.017 credits assuming [Gen1 pricing](https://docs.snowflake.com/en/user-guide/warehouses-overview). Metering ended before suspension. Exact run credits remain unconfirmed. The 30-second limit applies to each statement.

Use roughly $153M to $243M less average funding required. Inventory exceeds the net benefit because collections offset part of it. The four-quarter average inventory days were 130.56 versus 135.90 in Q3 2025. Neither benchmark proves physical turnover improved or cash was saved.

Gavin independently ran the local build with 17 successes. Gavin’s revised explain-back is in LEARNING.md.

Fastenal has 20 quarters of balances and income figures through September 2026. Gavin verified September 2025 net working capital by hand. Live SEC extraction and offline replay passed the gross profit identity for all 20 quarters. Q3 sales grew 15.5% year over year versus 19.9% for ending receivables. Management cites larger customers with longer payment terms. This does not establish late payment.

## Review checkpoint

Claude reviewed the extraction. Both scripts now check exact dates. Income checks cover filing links, Q4 flags and seven earnings-release comparisons. Six matched exactly. See README for the Q4 2021 sales exception. Claude independently reproduced the net estimate in SQLite.

## First session

Use Fastenal’s [September 2025 quarterly filing](https://www.sec.gov/Archives/edgar/data/815556/000081555625000119/fast-20250930.htm). Find receivables, inventory and accounts payable. Reproduce the reported $2,725.3 million net trade working capital using the three balances. Then check whether Python can retrieve the same values from SEC Company Facts. Save dates, units and filing identifiers. Explain any mismatch before expanding.

## Later milestones

Compare a simple forecast with actual outcomes using only information available at each forecast date. Export a snapshot for the Tableau dashboard and a short management memo. Keep average investment separate from quarter-end balances. Evaluate cached AI extraction of management explanations before attempting a small read-only agent.

## Roles and handoff

Gavin owns decisions and verifies results. Codex implements and explains changes. Claude reviews calculations and code. Muse tracks milestones and turns feedback into the next small task.

Each update should state what changed, evidence checked, open issues and next task. Share only the latest version plus any relevant public code or outputs.

## Local forecast checkpoint

Design committed in 809f6ca before scoring. Run `sh run_local.sh`. All three local views and 14 tests passed, including both historical benchmarks and growth-aware counts. The forecast rejected same-day filings. There are 42 overlapping predictions. Next-quarter average WC error averaged $127.36M absolute across 12 cases versus $146.84M projected extra for Q4 2026. See README for driver errors and assumptions. The two historical benchmarks are examples, not limits.

A pattern scan of 59 unique reachable Git blobs before forecast implementation found no matches for checked password, token, private key header or known account ID patterns. Git ignored profiles.yml, .pem and .p8 samples. This is a limited scan. No cloud rerun. The launcher now rejects the three named admin roles and the example defaults to RADAR_DEV. That role and durable authentication still need setup. Never reuse ACCOUNTADMIN for a build. Metering, the Q4 2021 discrepancy and expanding the workbook remain open.

## December 18 portfolio checkpoint

Gavin explained staging, assumptions, leakage, inventory sensitivity and forecast uncertainty. The executive memo, offline page, PNG and import notebook are committed together. Tableau was selected for delivery. No hosted app or cloud rerun. Local dbt returned 17 successes. The five-control notebook cell executed locally and rendered checks passed at base, 124.46 and 130.91 inventory days. The frozen forecast is unchanged. The seasonal sensitivity gives $89.82M less average investment. On 12 next-quarter cases, flat carry missed by $55.05M versus $127.36M for the model and $106.31M for sales-scaled carry.

## December 19 review

Exported Tableau workbook passed the 124.46-day slider check and undo. All reference values stayed fixed. Q3 2026 AR, inventory and AP matched the 10-Q. Recomputed MAEs and four seasonal changes locally. The frozen base is a full-rebound stress case. Only the offline scenario uses directional amber and teal. No cloud run.

[Open the live Tableau dashboard](https://public.tableau.com/app/profile/gavin.stanesa/viz/FastenalDashboard_17977031129100/FastenalQ4funding). Published December 19. The clean share URL loaded the inventory control and the $127.36M model and $55.05M flat-carry errors. The exact 124.46 test was on Desktop. Keep cloud access, metering and the Q4 2021 exception open. No stretch features started.
