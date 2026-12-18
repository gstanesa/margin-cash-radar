-- Fastenal-Completed.xlsx C19:D22. Compare at displayed precision.
with expected as (
 select date '2025-09-30' as q, 57.61 as ar, 135.90 as inv, 26.17 as ap, 167.34 as cycle
 union all select date '2026-09-30', 59.25, 118.90, 28.63, 149.52
)
select e.q from expected e left join {{ ref('quarterly_metrics') }} m on e.q=m.quarter_end
where round(m.dso,2) is distinct from e.ar or round(m.dio,2) is distinct from e.inv
   or round(m.dpo,2) is distinct from e.ap or round(m.ccc,2) is distinct from e.cycle
