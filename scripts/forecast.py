"""Run through sh run_local.sh. Amounts in USD millions, rates in percent."""
import csv
import sys
from datetime import date, timedelta
from statistics import mean
from pathlib import Path

import duckdb

DAY = timedelta(days=1)
DRIVERS = ['growth_pct', 'margin_pct', 'dso', 'dio', 'dpo']
SCORES = DRIVERS + ['sales_m', 'gross_profit_m', 'average_wc_m']


def predict(history, cutoff, horizon, shift=0):
    if len(history) < 8 or any(r['filed'] >= cutoff for r in history):
        raise ValueError('Insufficient history or filing at/after cutoff')
    origin = history[-1]
    ref = history[horizon - 5]
    end = ref['quarter_end'].replace(year=ref['quarter_end'].year + 1)
    if cutoff > end:
        raise ValueError('Target already closed')
    days = (end - date(end.year, end.month - 2, 1)).days + 1
    growth = 100 * (sum(r['sales_m'] for r in history[-4:]) /
                    sum(r['sales_m'] for r in history[-8:-4]) - 1) + shift
    sales = ref['sales_m'] * (1 + growth / 100)
    profit = sales * ref['margin_pct'] / 100
    cost = sales - profit
    ar = sales * ref['dso'] / days
    inventory = cost * ref['dio'] / days
    ap = cost * ref['dpo'] / days
    wc = ar + inventory - ap
    extra = wc - origin['average_wc_m']
    required = max(0, extra * days / cost)
    assert abs(wc - required * cost / days - min(wc, origin['average_wc_m'])) < 1e-7
    assert abs(profit + cost - sales) < 1e-7
    return dict(cutoff=cutoff, target=end, horizon=horizon, days=days,
                growth_pct=growth, margin_pct=ref['margin_pct'], dso=ref['dso'],
                dio=ref['dio'], dpo=ref['dpo'], sales_m=sales, gross_profit_m=profit,
                average_wc_m=wc, extra_m=extra, required_dio_reduction=required)


def save(name, rows):
    with Path(__file__).resolve().parents[1].joinpath('outputs', name + '.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 6) if isinstance(v, float) else v
                             for k, v in row.items()})


def run(rows):
    assert all(a['filed'] < b['filed'] for a, b in zip(rows, rows[1:]))
    try:
        predict(rows, rows[-1]['filed'], 1)
    except ValueError:
        pass
    else:
        raise AssertionError('Accepted same-day filing')
    scenarios, errors = [], []
    for n in range(8, len(rows) + 1):
        history = rows[:n]
        cutoff = history[-1]['filed'] + DAY
        for h in range(1, 5):
            if n == len(rows):
                for label, shift in [('base', 0), ('downside', -5), ('upside', 5)]:
                    scenarios.append(dict(scenario=label, **predict(history, cutoff, h, shift)))
            elif n + h <= len(rows):
                f = predict(history, cutoff, h)
                actual = rows[n + h - 1].copy()
                assert f['target'] == actual['quarter_end'] and cutoff < actual['filed']
                actual['growth_pct'] = 100 * (actual['sales_m'] / history[h-5]['sales_m'] - 1)
                last = history[-1]['average_wc_m']
                level = actual['average_wc_m']
                scaled = last * f['sales_m'] / history[-1]['sales_m']
                errors.append(dict(f, actual_filed=actual['filed'],
                                   carry_error_m=last-level, scaled_error_m=scaled-level,
                                   absolute_pct_error=100*abs(f['average_wc_m']-level)/level,
                                   **{k+'_error': f[k]-actual[k] for k in SCORES}))
    assert len(scenarios) == 12 and len(errors) == sum(len(rows)-7-h for h in range(1,5))
    # Separate post-review sensitivity. Preserve the locked base predictions.
    base = scenarios[0]
    seasonal = rows[-1]['dio'] + rows[-4]['dio'] - rows[-5]['dio']
    daily = (base['sales_m'] - base['gross_profit_m']) / base['days']
    cases = []
    for label, dio in [('prior Q4', base['dio']), ('seasonal change', seasonal),
                       ('hold latest', rows[-1]['dio'])]:
        change = base['extra_m'] + daily * (dio-base['dio'])
        cases.append(dict(case=label, dio=dio, extra_m=change))
    save('inventory_sensitivity', cases)
    save('forecast', scenarios)
    save('backtest', errors)
    print('Horizon, count, MAE:', *SCORES, 'carry_MAE_m scaled_MAE_m model_MAPE_pct')
    for h in range(1, 5):
        group = [e for e in errors if e['horizon'] == h]
        print(h, len(group), *[round(mean(abs(e[k+'_error']) for e in group), 2)
                               for k in SCORES],
              *[round(mean(abs(e[k]) for e in group), 2)
                for k in ('carry_error_m', 'scaled_error_m', 'absolute_pct_error')])


if __name__ == '__main__':
    with duckdb.connect(sys.argv[1], read_only=True) as db:
        data = db.execute("""select quarter_end, filed, sales/1e6 as sales_m,
            gross_profit/1e6 as gross_profit_m, gross_margin_pct as margin_pct,
            dso,dio,dpo,average_wc/1e6 as average_wc_m
            from quarterly_metrics order by quarter_end""")
        fields = [d[0] for d in data.description]
        run([dict(zip(fields, r)) for r in data.fetchall()])
